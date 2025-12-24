"""
Anam AI Service
Integration with Anam AI for avatar and voice capabilities
"""

from typing import Dict, Any, Optional, AsyncIterator
import httpx
from backend.config.settings import Settings
from backend.utils.logger import logger


class AnamAIService:
    """
    Service for Anam AI avatar integration
    Provides text-to-speech, speech-to-text, and avatar streaming
    """
    
    def __init__(self):
        self.settings = Settings()
        
        if not self.settings.anam_api_key:
            raise ValueError("ANAM_API_KEY not found in environment")
        
        # Anam AI API configuration
        self.api_key = self.settings.anam_api_key
        self.base_url = "https://api.anam.ai/v1"
        
        # Avatar configuration
        self.avatar_id = self.settings.anam_avatar_id
        self.voice_profile = self.settings.anam_voice_profile
        self.speech_rate = self.settings.anam_speech_rate
        self.language = self.settings.anam_language
        
        # HTTP client
        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            },
            timeout=30.0
        )
        
        logger.info(
            f"AnamAIService initialized: avatar={self.avatar_id}, "
            f"voice={self.voice_profile}, language={self.language}"
        )
    
    async def create_session(
        self,
        user_id: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Create a new avatar session by getting a session token from Anam AI
        
        Args:
            user_id: User identifier
            metadata: Optional session metadata
            
        Returns:
            Session information with session_token for frontend SDK
        """
        try:
            logger.info(f"Creating Anam AI session token for user: {user_id}")
            
            # Anam AI requires getting a session token first
            payload = {
                "personaConfig": {
                    "name": "Timesheet Assistant",
                    "avatarId": self.avatar_id or "30fa96d0-26c4-4e55-94a0-517025942e18",
                    "voiceId": self.voice_profile or "6bfbe25a-979d-40f3-a92b-5394170af54b",
                    "systemPrompt": "You are a helpful timesheet and HR assistant for iTimeGov. Answer questions about timesheet submission, approval workflows, overtime policies, and related procedures."
                }
            }
            
            response = await self.client.post("/auth/session-token", json=payload)
            response.raise_for_status()
            
            data = response.json()
            session_token = data.get("sessionToken")
            
            logger.info(f"Session token created for user: {user_id}")
            
            return {
                "session_id": f"anam_{user_id}",
                "session_token": session_token,
                "user_id": user_id
            }
            
        except httpx.HTTPStatusError as e:
            logger.error(f"Failed to create session: {e.response.status_code} - {e.response.text}")
            raise
        except Exception as e:
            logger.error(f"Session creation error: {str(e)}")
            raise
    
    async def send_message(
        self,
        session_id: str,
        message: str,
        stream: bool = False
    ) -> Dict[str, Any]:
        """
        Send text message to avatar
        
        Args:
            session_id: Active session ID
            message: Text message to send
            stream: Enable streaming response
            
        Returns:
            Response with avatar reply and audio URL
        """
        try:
            logger.info(f"Sending message to session {session_id}: {message[:50]}...")
            
            payload = {
                "message": message,
                "stream": stream
            }
            
            response = await self.client.post(
                f"/sessions/{session_id}/messages",
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            logger.info(f"Avatar response received: {len(data.get('reply', ''))} chars")
            
            return data
            
        except httpx.HTTPStatusError as e:
            logger.error(f"Failed to send message: {e.response.status_code}")
            raise
        except Exception as e:
            logger.error(f"Message send error: {str(e)}")
            raise
    
    async def stream_message(
        self,
        session_id: str,
        message: str
    ) -> AsyncIterator[Dict[str, Any]]:
        """
        Stream avatar response in real-time
        
        Args:
            session_id: Active session ID
            message: Text message to send
            
        Yields:
            Chunks of avatar response with audio and text
        """
        try:
            logger.info(f"Streaming message to session {session_id}")
            
            payload = {
                "message": message,
                "stream": True
            }
            
            async with self.client.stream(
                "POST",
                f"/sessions/{session_id}/messages",
                json=payload
            ) as response:
                response.raise_for_status()
                
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]  # Remove "data: " prefix
                        if data.strip() and data != "[DONE]":
                            try:
                                import json
                                chunk = json.loads(data)
                                yield chunk
                            except json.JSONDecodeError:
                                continue
            
            logger.info("Streaming completed")
            
        except Exception as e:
            logger.error(f"Streaming error: {str(e)}")
            raise
    
    async def text_to_speech(
        self,
        text: str,
        voice_profile: Optional[str] = None
    ) -> bytes:
        """
        Convert text to speech audio
        
        Args:
            text: Text to convert
            voice_profile: Optional voice profile override
            
        Returns:
            Audio data as bytes
        """
        try:
            logger.info(f"Converting text to speech: {len(text)} chars")
            
            payload = {
                "text": text,
                "voice_profile": voice_profile or self.voice_profile,
                "language": self.language,
                "speech_rate": self.speech_rate
            }
            
            response = await self.client.post("/tts", json=payload)
            response.raise_for_status()
            
            audio_data = response.content
            logger.info(f"TTS generated: {len(audio_data)} bytes")
            
            return audio_data
            
        except Exception as e:
            logger.error(f"TTS error: {str(e)}")
            raise
    
    async def speech_to_text(
        self,
        audio_data: bytes,
        language: Optional[str] = None
    ) -> str:
        """
        Convert speech audio to text
        
        Args:
            audio_data: Audio data as bytes
            language: Optional language override
            
        Returns:
            Transcribed text
        """
        try:
            logger.info(f"Converting speech to text: {len(audio_data)} bytes")
            
            files = {
                "audio": ("audio.wav", audio_data, "audio/wav")
            }
            
            data = {
                "language": language or self.language
            }
            
            response = await self.client.post(
                "/stt",
                files=files,
                data=data
            )
            response.raise_for_status()
            
            result = response.json()
            text = result.get("text", "")
            
            logger.info(f"STT transcribed: {len(text)} chars")
            
            return text
            
        except Exception as e:
            logger.error(f"STT error: {str(e)}")
            raise
    
    async def close_session(self, session_id: str) -> bool:
        """
        Close an active avatar session
        
        Args:
            session_id: Session ID to close
            
        Returns:
            Success status
        """
        try:
            logger.info(f"Closing session: {session_id}")
            
            response = await self.client.delete(f"/sessions/{session_id}")
            response.raise_for_status()
            
            logger.info(f"Session closed: {session_id}")
            return True
            
        except Exception as e:
            logger.error(f"Session close error: {str(e)}")
            return False
    
    async def get_session_status(self, session_id: str) -> Dict[str, Any]:
        """
        Get status of an avatar session
        
        Args:
            session_id: Session ID to check
            
        Returns:
            Session status information
        """
        try:
            response = await self.client.get(f"/sessions/{session_id}")
            response.raise_for_status()
            
            return response.json()
            
        except Exception as e:
            logger.error(f"Failed to get session status: {str(e)}")
            raise
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()
        logger.info("AnamAIService client closed")

"""
Avatar Integration
Combines workflow, LLM, and Anam AI for complete avatar experience
"""

from typing import Dict, Any, Optional, AsyncIterator
from backend.agents.workflow import AgentWorkflow
from backend.services.anam_service import AnamAIService
from backend.agents.memory_agent import MemoryAgent
from backend.utils.logger import logger


class AvatarIntegration:
    """
    Complete avatar integration combining:
    - Agent workflow (retrieval + LLM)
    - Anam AI (avatar + voice)
    - Memory management
    """
    
    def __init__(self):
        self.workflow = AgentWorkflow()
        self.anam_service = AnamAIService()
        self.memory_agent = MemoryAgent()
        
        # Active sessions
        self.sessions: Dict[str, Dict[str, Any]] = {}
        
        logger.info("AvatarIntegration initialized")
    
    async def create_session(self, user_id: str) -> Dict[str, Any]:
        """
        Create new avatar session for user
        
        Args:
            user_id: User identifier
            
        Returns:
            Session information
        """
        try:
            # Create Anam AI session
            session_data = await self.anam_service.create_session(
                user_id=user_id,
                metadata={
                    "application": "iTimeGov Assistant",
                    "version": "1.0"
                }
            )
            
            session_id = session_data["session_id"]
            
            # Store session info
            self.sessions[session_id] = {
                "user_id": user_id,
                "created_at": session_data.get("created_at"),
                "avatar_id": session_data.get("avatar_id"),
                "status": "active"
            }
            
            logger.info(f"Avatar session created: {session_id} for user {user_id}")
            
            return {
                "session_id": session_id,
                "user_id": user_id,
                "avatar_url": session_data.get("avatar_url"),
                "status": "active"
            }
            
        except Exception as e:
            logger.error(f"Failed to create avatar session: {str(e)}")
            raise
    
    async def process_direct_query(
        self,
        question: str,
        user_id: str = "anonymous",
        include_audio: bool = False
    ) -> Dict[str, Any]:
        """
        Process a direct query without requiring a session
        
        Args:
            question: User question
            user_id: Optional user ID
            include_audio: Generate audio response
            
        Returns:
            Complete response with text (and optionally audio)
        """
        try:
            logger.info(f"Processing direct query from {user_id}")
            
            # Run agent workflow
            result = self.workflow.run(
                question=question,
                user_id=user_id
            )
            
            answer = result.get("answer", "I apologize, but I couldn't find an answer to your question.")
            confidence = result.get("confidence", 0.5)
            source = result.get("source", "knowledge_base")
            agent_path = result.get("agent_path", ["workflow"])
            
            # Store in memory
            try:
                self.memory_agent.add_to_memory(
                    user_id=user_id,
                    question=question,
                    answer=answer,
                    metadata={
                        "confidence": confidence,
                        "source": source
                    }
                )
            except Exception as mem_error:
                logger.warning(f"Memory storage failed (non-critical): {mem_error}")
            
            response_data = {
                "question": question,
                "answer": answer,
                "confidence": confidence,
                "source": source,
                "agent_path": agent_path
            }
            
            # Generate audio if requested
            if include_audio:
                try:
                    audio_data = await self.anam_service.text_to_speech(answer)
                    response_data["audio_data"] = audio_data
                except Exception as e:
                    logger.warning(f"Audio generation failed (non-critical): {e}")
            
            logger.info(f"Direct query processed: confidence={confidence:.2f}")
            
            return response_data
            
        except Exception as e:
            logger.error(f"Direct query processing error: {str(e)}")
            raise

    async def process_text_query(
        self,
        session_id: str,
        question: str,
        include_audio: bool = True
    ) -> Dict[str, Any]:
        """
        Process text query with avatar response
        
        Args:
            session_id: Active session ID (or user_id for direct queries)
            question: User question
            include_audio: Generate audio response
            
        Returns:
            Complete response with text and audio
        """
        try:
            # Try to get session, but allow direct queries if no session
            session = self.sessions.get(session_id)
            
            if session:
                user_id = session["user_id"]
            else:
                # Allow direct queries without session
                user_id = session_id
                logger.info(f"No session found for {session_id}, using as user_id for direct query")
            
            logger.info(f"Processing text query for user {user_id}")
            
            # Run agent workflow
            result = self.workflow.run(
                question=question,
                user_id=user_id
            )
            
            answer = result.get("answer", "")
            confidence = result.get("confidence", 0.0)
            source = result.get("source", "")
            agent_path = result.get("agent_path", [])
            
            # Store in memory
            self.memory_agent.add_to_memory(
                user_id=user_id,
                question=question,
                answer=answer,
                metadata={
                    "confidence": confidence,
                    "source": source,
                    "session_id": session_id
                }
            )
            
            response_data = {
                "session_id": session_id,
                "question": question,
                "answer": answer,
                "confidence": confidence,
                "source": source,
                "agent_path": agent_path
            }
            
            # Generate audio if requested
            if include_audio:
                try:
                    audio_data = await self.anam_service.text_to_speech(answer)
                    response_data["audio_data"] = audio_data
                    response_data["audio_size"] = len(audio_data)
                except Exception as e:
                    logger.warning(f"Failed to generate audio: {str(e)}")
                    response_data["audio_error"] = str(e)
            
            logger.info(f"Query processed successfully: {len(answer)} chars")
            
            return response_data
            
        except Exception as e:
            logger.error(f"Text query processing error: {str(e)}")
            raise
    
    async def process_voice_query(
        self,
        session_id: str,
        audio_data: bytes
    ) -> Dict[str, Any]:
        """
        Process voice query with avatar response
        
        Args:
            session_id: Active session ID
            audio_data: Voice audio data
            
        Returns:
            Complete response with transcription and audio reply
        """
        try:
            logger.info(f"Processing voice query for session {session_id}")
            
            # Convert speech to text
            question = await self.anam_service.speech_to_text(audio_data)
            logger.info(f"Transcribed: {question}")
            
            # Process as text query with audio
            response = await self.process_text_query(
                session_id=session_id,
                question=question,
                include_audio=True
            )
            
            response["transcription"] = question
            response["input_type"] = "voice"
            
            return response
            
        except Exception as e:
            logger.error(f"Voice query processing error: {str(e)}")
            raise
    
    async def stream_response(
        self,
        session_id: str,
        question: str
    ) -> AsyncIterator[Dict[str, Any]]:
        """
        Stream avatar response in real-time
        
        Args:
            session_id: Active session ID
            question: User question
            
        Yields:
            Response chunks with text and audio
        """
        try:
            # Get user_id from session
            session = self.sessions.get(session_id)
            if not session:
                raise ValueError(f"Invalid session: {session_id}")
            
            user_id = session["user_id"]
            
            logger.info(f"Starting streaming response for session {session_id}")
            
            # Run workflow (non-streaming for now, but get full answer)
            result = self.workflow.run(
                question=question,
                user_id=user_id
            )
            
            answer = result.get("answer", "")
            
            # Stream to Anam AI
            async for chunk in self.anam_service.stream_message(
                session_id=session_id,
                message=answer
            ):
                yield {
                    "type": "chunk",
                    "data": chunk,
                    "session_id": session_id
                }
            
            # Final chunk with metadata
            yield {
                "type": "complete",
                "answer": answer,
                "confidence": result.get("confidence", 0.0),
                "source": result.get("source", ""),
                "agent_path": result.get("agent_path", []),
                "session_id": session_id
            }
            
            logger.info("Streaming response completed")
            
        except Exception as e:
            logger.error(f"Streaming error: {str(e)}")
            yield {
                "type": "error",
                "error": str(e),
                "session_id": session_id
            }
    
    async def close_session(self, session_id: str) -> bool:
        """
        Close avatar session
        
        Args:
            session_id: Session to close
            
        Returns:
            Success status
        """
        try:
            # Close Anam AI session
            await self.anam_service.close_session(session_id)
            
            # Remove from local sessions
            if session_id in self.sessions:
                self.sessions[session_id]["status"] = "closed"
                del self.sessions[session_id]
            
            logger.info(f"Avatar session closed: {session_id}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to close session: {str(e)}")
            return False
    
    async def get_session_info(self, session_id: str) -> Dict[str, Any]:
        """
        Get session information
        
        Args:
            session_id: Session ID
            
        Returns:
            Session details
        """
        if session_id not in self.sessions:
            raise ValueError(f"Session not found: {session_id}")
        
        local_info = self.sessions[session_id]
        
        # Get remote status
        try:
            remote_info = await self.anam_service.get_session_status(session_id)
            return {
                **local_info,
                "remote_status": remote_info
            }
        except Exception as e:
            logger.warning(f"Failed to get remote status: {str(e)}")
            return local_info
    
    async def cleanup(self):
        """Close all sessions and cleanup resources"""
        logger.info("Cleaning up avatar integration...")
        
        # Close all active sessions
        for session_id in list(self.sessions.keys()):
            await self.close_session(session_id)
        
        # Close Anam service
        await self.anam_service.close()
        
        logger.info("Avatar integration cleanup complete")

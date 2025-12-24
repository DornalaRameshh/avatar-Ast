"""
LLM Service
Wrapper for Cerebras Cloud SDK with llama3.1-70b model
"""

from typing import List, Dict, Any, Optional
from cerebras.cloud.sdk import Cerebras
from backend.config.settings import Settings
from backend.utils.logger import logger


class LLMService:
    """
    Service for LLM inference using Cerebras Cloud
    Supports streaming and non-streaming responses
    """
    
    def __init__(self):
        self.settings = Settings()
        
        # Initialize Cerebras client
        if not self.settings.cerebras_api_key:
            raise ValueError("CEREBRAS_API_KEY not found in environment")
        
        self.client = Cerebras(api_key=self.settings.cerebras_api_key)
        # Use correct Cerebras model name: llama3.1-8b
        self.model = "llama3.1-8b"
        self.temperature = self.settings.cerebras_temperature
        self.max_tokens = self.settings.cerebras_max_tokens
        
        logger.info(
            f"LLMService initialized: {self.model}, "
            f"temp={self.temperature}, max_tokens={self.max_tokens}"
        )
    
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        stop_sequences: Optional[List[str]] = None
    ) -> str:
        """
        Generate completion from prompt
        
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            temperature: Override default temperature
            max_tokens: Override default max tokens
            stop_sequences: Optional stop sequences
            
        Returns:
            Generated text
        """
        try:
            # Build messages
            messages = []
            
            if system_prompt:
                messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            # Call Cerebras API
            logger.info(f"LLM request: {len(prompt)} chars, model={self.model}")
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature or self.temperature,
                max_tokens=max_tokens or self.max_tokens,
                stop=stop_sequences
            )
            
            # Extract generated text
            generated_text = response.choices[0].message.content
            
            logger.info(
                f"LLM response: {len(generated_text)} chars, "
                f"usage: {response.usage.total_tokens} tokens"
            )
            
            return generated_text
            
        except Exception as e:
            logger.error(f"LLM generation failed: {str(e)}")
            raise
    
    def generate_with_messages(
        self,
        messages: List[Dict[str, str]],
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Generate completion from message history
        
        Args:
            messages: List of message dicts with role and content
            temperature: Override default temperature
            max_tokens: Override default max tokens
            
        Returns:
            Generated text
        """
        try:
            logger.info(
                f"LLM request: {len(messages)} messages, model={self.model}"
            )
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature or self.temperature,
                max_tokens=max_tokens or self.max_tokens
            )
            
            generated_text = response.choices[0].message.content
            
            logger.info(
                f"LLM response: {len(generated_text)} chars, "
                f"usage: {response.usage.total_tokens} tokens"
            )
            
            return generated_text
            
        except Exception as e:
            logger.error(f"LLM generation failed: {str(e)}")
            raise
    
    def stream_generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ):
        """
        Stream completion from prompt
        
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            temperature: Override default temperature
            max_tokens: Override default max tokens
            
        Yields:
            Text chunks as they are generated
        """
        try:
            # Build messages
            messages = []
            
            if system_prompt:
                messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            logger.info(f"LLM streaming request: model={self.model}")
            
            # Stream response
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature or self.temperature,
                max_tokens=max_tokens or self.max_tokens,
                stream=True
            )
            
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
            
            logger.info("LLM streaming complete")
            
        except Exception as e:
            logger.error(f"LLM streaming failed: {str(e)}")
            raise
    
    def count_tokens(self, text: str) -> int:
        """
        Estimate token count for text
        
        Args:
            text: Text to count tokens for
            
        Returns:
            Estimated token count
        """
        # Rough estimation: ~4 chars per token for English text
        return len(text) // 4
    
    def validate_response(
        self,
        response: str,
        context: str,
        min_length: int = 20
    ) -> Dict[str, Any]:
        """
        Validate LLM response quality
        
        Args:
            response: Generated response
            context: Source context used
            min_length: Minimum acceptable response length
            
        Returns:
            Validation results
        """
        validation = {
            "valid": True,
            "issues": []
        }
        
        # Check length
        if len(response) < min_length:
            validation["valid"] = False
            validation["issues"].append("Response too short")
        
        # Check for common error patterns
        error_patterns = [
            "i don't know",
            "i cannot answer",
            "no information",
            "insufficient context",
            "i apologize"
        ]
        
        response_lower = response.lower()
        for pattern in error_patterns:
            if pattern in response_lower:
                validation["valid"] = False
                validation["issues"].append(f"Contains error pattern: {pattern}")
        
        # Check for hallucination indicators
        if "according to" not in response_lower and "based on" not in response_lower:
            validation["issues"].append("Missing source attribution")
        
        return validation

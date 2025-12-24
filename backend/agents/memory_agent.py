"""
Memory Agent
Manages conversation context and user personalization using Mem0
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
from backend.agents.state import BaseAgent, AgentState
from backend.config.settings import Settings
from backend.utils.logger import logger

try:
    from mem0 import Memory
    MEM0_AVAILABLE = True
except ImportError:
    MEM0_AVAILABLE = False
    logger.warning("Mem0 not available. Memory features will be limited.")


class MemoryAgent(BaseAgent):
    """
    Manages conversation history and user context
    Uses Mem0 for intelligent memory management
    """
    
    def __init__(self):
        super().__init__("memory_agent")
        self.settings = Settings()
        
        # Initialize Mem0 if available
        self.mem0_client = None
        if MEM0_AVAILABLE and self.settings.mem0_api_key:
            try:
                self.mem0_client = Memory(
                    api_key=self.settings.mem0_api_key
                )
                logger.info(f"{self.name}: Mem0 initialized")
            except Exception as e:
                logger.error(f"{self.name}: Mem0 initialization failed - {str(e)}")
        else:
            logger.info(f"{self.name}: Running without Mem0 (local memory only)")
        
        # Local memory fallback
        self.local_memory: Dict[str, List[Dict[str, Any]]] = {}
    
    def execute(self, state: AgentState) -> AgentState:
        """
        Execute memory retrieval and context building
        
        Args:
            state: Current workflow state
            
        Returns:
            Updated state with conversation history
        """
        try:
            logger.info(f"{self.name}: Processing memory context")
            
            # Update state tracking
            state = self._add_to_path(state)
            state = self._set_timestamp(state)
            
            user_id = state.get("user_id", "anonymous")
            question = state.get("question", "")
            
            # Retrieve conversation history
            history = self._get_conversation_history(user_id)
            state["conversation_history"] = history
            
            # Retrieve user context
            user_context = self._get_user_context(user_id)
            state["user_context"] = user_context
            
            logger.info(
                f"{self.name}: Retrieved {len(history)} conversation turns "
                f"for user {user_id}"
            )
            
            return state
            
        except Exception as e:
            logger.error(f"{self.name}: Error - {str(e)}")
            state["error"] = str(e)
            return state
    
    def _get_conversation_history(self, user_id: str, limit: int = 10) -> List[Dict[str, str]]:
        """
        Get recent conversation history
        
        Args:
            user_id: User identifier
            limit: Maximum number of turns to retrieve
            
        Returns:
            List of conversation turns
        """
        if self.mem0_client:
            try:
                # Get from Mem0
                memories = self.mem0_client.get_all(user_id=user_id)
                
                # Convert to conversation format
                history = []
                for memory in memories[:limit]:
                    history.append({
                        "role": "user" if memory.get("type") == "user" else "assistant",
                        "content": memory.get("text", ""),
                        "timestamp": memory.get("created_at", "")
                    })
                return history
                
            except Exception as e:
                logger.error(f"{self.name}: Mem0 retrieval failed - {str(e)}")
        
        # Fallback to local memory
        return self.local_memory.get(user_id, [])[-limit:]
    
    def _get_user_context(self, user_id: str) -> Dict[str, Any]:
        """
        Get user-specific context and preferences
        
        Args:
            user_id: User identifier
            
        Returns:
            User context dictionary
        """
        if self.mem0_client:
            try:
                # Get user profile from Mem0
                memories = self.mem0_client.get_all(
                    user_id=user_id,
                    limit=5
                )
                
                return {
                    "user_id": user_id,
                    "memory_count": len(memories),
                    "has_history": len(memories) > 0
                }
                
            except Exception as e:
                logger.error(f"{self.name}: Context retrieval failed - {str(e)}")
        
        # Fallback
        return {
            "user_id": user_id,
            "memory_count": len(self.local_memory.get(user_id, [])),
            "has_history": user_id in self.local_memory
        }
    
    def add_to_memory(
        self,
        user_id: str,
        question: str,
        answer: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> bool:
        """
        Add interaction to memory
        
        Args:
            user_id: User identifier
            question: User question
            answer: Assistant answer
            metadata: Additional metadata
            
        Returns:
            Success status
        """
        try:
            if self.mem0_client:
                # Add to Mem0
                self.mem0_client.add(
                    messages=[
                        {"role": "user", "content": question},
                        {"role": "assistant", "content": answer}
                    ],
                    user_id=user_id,
                    metadata=metadata or {}
                )
                logger.info(f"{self.name}: Added to Mem0 for user {user_id}")
            
            # Also store locally as backup
            if user_id not in self.local_memory:
                self.local_memory[user_id] = []
            
            self.local_memory[user_id].extend([
                {
                    "role": "user",
                    "content": question,
                    "timestamp": datetime.now().isoformat()
                },
                {
                    "role": "assistant",
                    "content": answer,
                    "timestamp": datetime.now().isoformat()
                }
            ])
            
            return True
            
        except Exception as e:
            logger.error(f"{self.name}: Failed to add to memory - {str(e)}")
            return False
    
    def clear_user_memory(self, user_id: str) -> bool:
        """
        Clear memory for specific user
        
        Args:
            user_id: User identifier
            
        Returns:
            Success status
        """
        try:
            if self.mem0_client:
                self.mem0_client.delete_all(user_id=user_id)
            
            if user_id in self.local_memory:
                del self.local_memory[user_id]
            
            logger.info(f"{self.name}: Cleared memory for user {user_id}")
            return True
            
        except Exception as e:
            logger.error(f"{self.name}: Failed to clear memory - {str(e)}")
            return False
    
    def search_memory(self, user_id: str, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search user's conversation history
        
        Args:
            user_id: User identifier
            query: Search query
            limit: Maximum results
            
        Returns:
            Relevant memory entries
        """
        try:
            if self.mem0_client:
                results = self.mem0_client.search(
                    query=query,
                    user_id=user_id,
                    limit=limit
                )
                return results
            
            # Fallback: simple keyword search in local memory
            history = self.local_memory.get(user_id, [])
            query_lower = query.lower()
            
            matches = [
                entry for entry in history
                if query_lower in entry.get("content", "").lower()
            ]
            
            return matches[:limit]
            
        except Exception as e:
            logger.error(f"{self.name}: Memory search failed - {str(e)}")
            return []

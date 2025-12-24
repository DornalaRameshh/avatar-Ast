"""
FAQ Agent
Handles frequently asked questions with fast lookups
"""

from typing import Dict, Any, List, Optional
from backend.agents.state import BaseAgent, AgentState
from backend.services.vector_store import VectorStore
from backend.utils.logger import logger


class FAQAgent(BaseAgent):
    """
    Fast FAQ lookup agent
    Searches FAQ-categorized documents for common questions
    """
    
    def __init__(self):
        super().__init__("faq_agent")
        self.vector_store = VectorStore()
        
        # Common FAQ patterns
        self.faq_patterns = [
            "how do i", "how to", "can i", "what is",
            "where do i", "when can i", "why",
            "who", "what happens", "deadline"
        ]
        
        logger.info(f"{self.name} initialized")
    
    def execute(self, state: AgentState) -> AgentState:
        """
        Execute FAQ search
        
        Args:
            state: Current workflow state
            
        Returns:
            Updated state with FAQ answer
        """
        try:
            logger.info(f"{self.name}: Processing FAQ question")
            
            # Update state tracking
            state = self._add_to_path(state)
            state = self._set_timestamp(state)
            
            question = state.get("question", "")
            
            # Search FAQ documents
            logger.info(f"{self.name}: Searching FAQ database")
            results = self._search_faqs(question)
            
            # Store results
            state["retrieved_documents"] = results
            state["context"] = self._build_faq_context(results)
            state["source"] = "FAQ Database"
            state["confidence"] = results[0]["score"] if results else 0.0
            
            logger.info(
                f"{self.name}: Retrieved {len(results)} FAQ entries, "
                f"confidence: {state['confidence']:.2f}"
            )
            
            return state
            
        except Exception as e:
            logger.error(f"{self.name}: Error - {str(e)}")
            state["error"] = str(e)
            return state
    
    def _search_faqs(self, query: str) -> List[Dict[str, Any]]:
        """
        Search FAQ documents
        
        Args:
            query: Search query
            
        Returns:
            FAQ results
        """
        try:
            # Try FAQ-filtered search first
            results = self.vector_store.search(
                query=query,
                top_k=3,
                filter_metadata={"category": "faq"}
            )
            
            # If no FAQ results, try general search
            if not results or len(results) == 0:
                logger.info(f"{self.name}: No FAQ docs found, trying general search")
                results = self.vector_store.search(query=query, top_k=3)
            
            return results
            
        except Exception as e:
            logger.error(f"{self.name}: Search error - {str(e)}")
            return []
    
    def _build_faq_context(self, results: List[Dict[str, Any]]) -> str:
        """
        Build context from FAQ results
        
        Args:
            results: Search results
            
        Returns:
            Formatted FAQ context
        """
        if not results:
            return "No FAQ information found."
        
        context_parts = ["=== FREQUENTLY ASKED QUESTIONS ===\n"]
        
        for i, result in enumerate(results, 1):
            content = result['content']
            score = result['score']
            
            # FAQ entries are usually self-contained Q&A
            context_parts.append(
                f"\nQ&A {i} (relevance: {score:.2f}):\n{content}\n"
            )
        
        return "\n".join(context_parts)
    
    def is_faq_question(self, question: str) -> bool:
        """
        Check if question matches FAQ pattern
        
        Args:
            question: User question
            
        Returns:
            True if FAQ-like question
        """
        question_lower = question.lower()
        return any(pattern in question_lower for pattern in self.faq_patterns)
    
    def get_top_faqs(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get top FAQ entries
        
        Args:
            limit: Number of FAQs to return
            
        Returns:
            List of FAQ documents
        """
        try:
            return self.vector_store.search_by_metadata(
                metadata_filter={"category": "faq"},
                limit=limit
            )
        except Exception as e:
            logger.error(f"{self.name}: Error getting top FAQs - {str(e)}")
            return []

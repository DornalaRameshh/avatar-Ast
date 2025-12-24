"""
Policy Agent
Handles HR and compliance-related questions
"""

from typing import Dict, Any, List, Optional
from backend.agents.state import BaseAgent, AgentState
from backend.services.vector_store import VectorStore
from backend.utils.logger import logger


class PolicyAgent(BaseAgent):
    """
    Specialized agent for HR policies and compliance questions
    Filters for policy-related documents
    """
    
    def __init__(self):
        super().__init__("policy_agent")
        self.vector_store = VectorStore()
        self.policy_keywords = [
            "policy", "rule", "regulation", "compliance",
            "hr", "approval", "overtime", "vacation",
            "leave", "holiday", "deadline"
        ]
        logger.info(f"{self.name} initialized")
    
    def execute(self, state: AgentState) -> AgentState:
        """
        Execute policy search and context building
        
        Args:
            state: Current workflow state
            
        Returns:
            Updated state with policy information
        """
        try:
            logger.info(f"{self.name}: Processing policy question")
            
            # Update state tracking
            state = self._add_to_path(state)
            state = self._set_timestamp(state)
            
            question = state.get("question", "")
            
            # Search with policy filter
            logger.info(f"{self.name}: Searching policy documents")
            results = self._search_policies(question)
            
            # Store results
            state["retrieved_documents"] = results
            state["context"] = self._build_policy_context(results)
            state["source"] = self._get_policy_sources(results)
            state["confidence"] = results[0]["score"] if results else 0.0
            
            logger.info(
                f"{self.name}: Retrieved {len(results)} policy documents, "
                f"confidence: {state['confidence']:.2f}"
            )
            
            return state
            
        except Exception as e:
            logger.error(f"{self.name}: Error - {str(e)}")
            state["error"] = str(e)
            return state
    
    def _search_policies(self, query: str) -> List[Dict[str, Any]]:
        """
        Search for policy documents
        
        Args:
            query: Search query
            
        Returns:
            Policy documents
        """
        # Try policy-filtered search first
        try:
            results = self.vector_store.search(
                query=query,
                top_k=4,
                filter_metadata={"category": "policy"}
            )
            
            # If no policy results, try general search
            if not results or len(results) == 0:
                logger.info(f"{self.name}: No policy docs found, trying general search")
                results = self.vector_store.search(query=query, top_k=4)
            
            return results
            
        except Exception as e:
            logger.error(f"{self.name}: Search error - {str(e)}")
            # Fallback to unfiltered search
            return self.vector_store.search(query=query, top_k=4)
    
    def _build_policy_context(self, results: List[Dict[str, Any]]) -> str:
        """
        Build context from policy documents
        
        Args:
            results: Search results
            
        Returns:
            Formatted policy context
        """
        if not results:
            return "No policy information found."
        
        context_parts = ["=== POLICY INFORMATION ===\n"]
        
        for i, result in enumerate(results, 1):
            source = result['metadata'].get('source', 'unknown')
            category = result['metadata'].get('category', 'general')
            content = result['content']
            score = result['score']
            
            context_parts.append(
                f"\n[Policy Source {i}: {source} | Category: {category} | "
                f"Relevance: {score:.2f}]\n{content}\n"
            )
        
        return "\n".join(context_parts)
    
    def _get_policy_sources(self, results: List[Dict[str, Any]]) -> str:
        """
        Extract policy source references
        
        Args:
            results: Search results
            
        Returns:
            Formatted source string
        """
        if not results:
            return "No policy sources"
        
        sources = []
        for result in results:
            source = result['metadata'].get('source', 'unknown')
            sources.append(source)
        
        return "Policy documents: " + ", ".join(set(sources))
    
    def is_policy_question(self, question: str) -> bool:
        """
        Check if question is policy-related
        
        Args:
            question: User question
            
        Returns:
            True if policy-related
        """
        question_lower = question.lower()
        return any(keyword in question_lower for keyword in self.policy_keywords)

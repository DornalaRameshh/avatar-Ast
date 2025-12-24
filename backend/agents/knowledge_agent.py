"""
Knowledge Agent
Handles general "how-to" questions using RAG
"""

from typing import Dict, Any, List, Optional
from backend.agents.state import BaseAgent, AgentState
from backend.services.vector_store import VectorStore
from backend.utils.logger import logger


class KnowledgeAgent(BaseAgent):
    """
    Retrieves relevant documents and provides answers to how-to questions
    Uses RAG (Retrieval Augmented Generation) pattern
    """
    
    def __init__(self):
        super().__init__("knowledge_agent")
        self.vector_store = VectorStore()
        logger.info(f"{self.name} initialized")
    
    def execute(self, state: AgentState) -> AgentState:
        """
        Execute knowledge retrieval and answer generation
        
        Args:
            state: Current workflow state with question
            
        Returns:
            Updated state with retrieved documents and context
        """
        try:
            logger.info(f"{self.name}: Processing question")
            
            # Update state tracking
            state = self._add_to_path(state)
            state = self._set_timestamp(state)
            
            question = state.get("question", "")
            
            # Retrieve relevant documents
            logger.info(f"{self.name}: Searching knowledge base")
            results = self.vector_store.search(
                query=question,
                top_k=4
            )
            
            # Store retrieved documents
            state["retrieved_documents"] = results
            
            # Extract context
            context = self._build_context(results)
            
            # Store for next agent (synthesizer/LLM)
            state["context"] = context
            state["source"] = self._get_sources(results)
            state["confidence"] = results[0]["score"] if results else 0.0
            
            logger.info(
                f"{self.name}: Retrieved {len(results)} documents, "
                f"confidence: {state['confidence']:.2f}"
            )
            
            return state
            
        except Exception as e:
            logger.error(f"{self.name}: Error - {str(e)}")
            state["error"] = str(e)
            return state
    
    def _build_context(self, results: List[Dict[str, Any]]) -> str:
        """
        Build context string from retrieved documents
        
        Args:
            results: Search results from vector store
            
        Returns:
            Formatted context string
        """
        if not results:
            return "No relevant information found."
        
        context_parts = []
        for i, result in enumerate(results, 1):
            source = result['metadata'].get('source', 'unknown')
            content = result['content']
            score = result['score']
            
            context_parts.append(
                f"[Source {i}: {source} (relevance: {score:.2f})]\n{content}\n"
            )
        
        return "\n".join(context_parts)
    
    def _get_sources(self, results: List[Dict[str, Any]]) -> str:
        """
        Extract source references from results
        
        Args:
            results: Search results
            
        Returns:
            Formatted source string
        """
        if not results:
            return "No sources"
        
        sources = set()
        for result in results:
            source = result['metadata'].get('source', 'unknown')
            category = result['metadata'].get('category', 'general')
            sources.add(f"{source} ({category})")
        
        return ", ".join(sorted(sources))
    
    def search_documents(self, query: str, category: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search for documents with optional category filter
        
        Args:
            query: Search query
            category: Optional category filter (guide, policy, faq)
            
        Returns:
            List of matching documents
        """
        filter_metadata = {"category": category} if category else None
        
        return self.vector_store.search(
            query=query,
            top_k=4,
            filter_metadata=filter_metadata
        )

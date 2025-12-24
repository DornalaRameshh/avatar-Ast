"""
Synthesizer Agent
Combines retrieved context with LLM to generate final answers
"""

from typing import Dict, Any
from backend.agents.state import BaseAgent, AgentState
from backend.services.llm_service import LLMService
from backend.prompts.templates import PromptTemplates
from backend.utils.logger import logger


class SynthesizerAgent(BaseAgent):
    """
    Final agent that synthesizes answers using LLM and retrieved context
    Routes to appropriate prompt template based on previous agent
    """
    
    def __init__(self):
        super().__init__("synthesizer_agent")
        self.llm_service = LLMService()
        logger.info(f"{self.name} initialized")
    
    def execute(self, state: AgentState) -> AgentState:
        """
        Generate final answer using LLM and context
        
        Args:
            state: Current workflow state with context and question
            
        Returns:
            Updated state with generated answer
        """
        try:
            logger.info(f"{self.name}: Generating answer")
            
            # Update state tracking
            state = self._add_to_path(state)
            state = self._set_timestamp(state)
            
            question = state.get("question", "")
            context = state.get("context", "")
            conversation_history = state.get("conversation_history", [])
            agent_path = state.get("agent_path", [])
            
            # Determine which agent retrieved the context
            retrieval_agent = self._get_retrieval_agent(agent_path)
            
            # Build appropriate prompt
            prompt = self._build_prompt(
                question=question,
                context=context,
                retrieval_agent=retrieval_agent,
                history=conversation_history
            )
            
            # Generate answer
            logger.info(f"{self.name}: Calling LLM (agent: {retrieval_agent})")
            answer = self.llm_service.generate(
                prompt=prompt,
                system_prompt=PromptTemplates.BASE_SYSTEM_PROMPT
            )
            
            # Validate response
            validation = self.llm_service.validate_response(
                response=answer,
                context=context
            )
            
            # Store answer
            state["answer"] = answer
            state["validation"] = validation
            
            logger.info(
                f"{self.name}: Answer generated ({len(answer)} chars), "
                f"valid={validation['valid']}"
            )
            
            if not validation["valid"]:
                logger.warning(f"{self.name}: Validation issues: {validation['issues']}")
            
            return state
            
        except Exception as e:
            logger.error(f"{self.name}: Error - {str(e)}")
            state["error"] = str(e)
            state["answer"] = "I apologize, but I encountered an error generating the answer. Please try again."
            return state
    
    def _get_retrieval_agent(self, agent_path: list) -> str:
        """
        Determine which agent retrieved the context
        
        Args:
            agent_path: List of agent names in execution path
            
        Returns:
            Retrieval agent name
        """
        # Look for retrieval agents in path
        retrieval_agents = ["knowledge_agent", "policy_agent", "faq_agent"]
        
        for agent in reversed(agent_path):
            if agent in retrieval_agents:
                return agent
        
        # Default to knowledge agent
        return "knowledge_agent"
    
    def _build_prompt(
        self,
        question: str,
        context: str,
        retrieval_agent: str,
        history: list
    ) -> str:
        """
        Build appropriate prompt based on agent type
        
        Args:
            question: User question
            context: Retrieved context
            retrieval_agent: Agent that retrieved context
            history: Conversation history
            
        Returns:
            Formatted prompt
        """
        # Use conversation history if available
        if history and len(history) > 0:
            return PromptTemplates.build_conversational_prompt(
                question=question,
                context=context,
                history=history
            )
        
        # Route to agent-specific prompt
        if retrieval_agent == "policy_agent":
            return PromptTemplates.build_policy_prompt(
                question=question,
                context=context
            )
        elif retrieval_agent == "faq_agent":
            return PromptTemplates.build_faq_prompt(
                question=question,
                context=context
            )
        else:
            return PromptTemplates.build_knowledge_prompt(
                question=question,
                context=context
            )
    
    def generate_streaming(self, state: AgentState):
        """
        Generate answer with streaming for real-time response
        
        Args:
            state: Current workflow state
            
        Yields:
            Text chunks as they are generated
        """
        try:
            logger.info(f"{self.name}: Starting streaming generation")
            
            question = state.get("question", "")
            context = state.get("context", "")
            agent_path = state.get("agent_path", [])
            
            retrieval_agent = self._get_retrieval_agent(agent_path)
            prompt = self._build_prompt(
                question=question,
                context=context,
                retrieval_agent=retrieval_agent,
                history=[]
            )
            
            # Stream response
            for chunk in self.llm_service.stream_generate(
                prompt=prompt,
                system_prompt=PromptTemplates.BASE_SYSTEM_PROMPT
            ):
                yield chunk
            
            logger.info(f"{self.name}: Streaming complete")
            
        except Exception as e:
            logger.error(f"{self.name}: Streaming error - {str(e)}")
            yield f"Error: {str(e)}"

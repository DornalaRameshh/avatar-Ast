"""
LangGraph Workflow
Orchestrates agent execution with conditional routing
"""

from typing import Dict, Any, Literal
from langgraph.graph import StateGraph, END
from backend.agents.state import AgentState
from backend.agents.supervisor_agent import SupervisorAgent
from backend.agents.knowledge_agent import KnowledgeAgent
from backend.agents.policy_agent import PolicyAgent
from backend.agents.faq_agent import FAQAgent
from backend.agents.memory_agent import MemoryAgent
from backend.agents.synthesizer_agent import SynthesizerAgent
from backend.utils.logger import logger


class AgentWorkflow:
    """
    LangGraph workflow for agent orchestration
    Routes queries through supervisor to specialized agents
    """
    
    def __init__(self):
        # Initialize agents
        self.supervisor = SupervisorAgent()
        self.knowledge_agent = KnowledgeAgent()
        self.policy_agent = PolicyAgent()
        self.faq_agent = FAQAgent()
        self.memory_agent = MemoryAgent()
        self.synthesizer = SynthesizerAgent()
        
        # Build workflow graph
        self.workflow = self._build_workflow()
        self.app = self.workflow.compile()
        
        logger.info("AgentWorkflow initialized with all agents including synthesizer")
    
    def _build_workflow(self) -> StateGraph:
        """
        Build LangGraph workflow with conditional routing
        
        Returns:
            Compiled workflow graph
        """
        # Create graph
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("supervisor", self.supervisor.execute)
        workflow.add_node("memory", self.memory_agent.execute)
        workflow.add_node("knowledge_agent", self.knowledge_agent.execute)
        workflow.add_node("policy_agent", self.policy_agent.execute)
        workflow.add_node("faq_agent", self.faq_agent.execute)
        workflow.add_node("synthesizer", self.synthesizer.execute)
        
        # Set entry point
        workflow.set_entry_point("memory")
        
        # Add edges
        # Memory -> Supervisor (always retrieve context first)
        workflow.add_edge("memory", "supervisor")
        
        # Supervisor -> Specialized agents (conditional routing)
        workflow.add_conditional_edges(
            "supervisor",
            self._route_to_agent,
            {
                "knowledge_agent": "knowledge_agent",
                "policy_agent": "policy_agent",
                "faq_agent": "faq_agent"
            }
        )
        
        # All specialized agents -> Synthesizer (generate final answer)
        workflow.add_edge("knowledge_agent", "synthesizer")
        workflow.add_edge("policy_agent", "synthesizer")
        workflow.add_edge("faq_agent", "synthesizer")
        
        # Synthesizer -> END
        workflow.add_edge("synthesizer", END)
        
        logger.info("Workflow graph built with conditional routing")
        
        return workflow
    
    def _route_to_agent(self, state: AgentState) -> str:
        """
        Routing function for conditional edges
        
        Args:
            state: Current state with routing decision
            
        Returns:
            Agent name to route to
        """
        next_agent = state.get("next_agent", "knowledge_agent")
        logger.info(f"Routing decision: {next_agent}")
        return next_agent
    
    def run(self, question: str, user_id: str = "anonymous") -> Dict[str, Any]:
        """
        Execute workflow for a question
        
        Args:
            question: User question
            user_id: User identifier
            
        Returns:
            Final state with answer
        """
        try:
            logger.info(f"Workflow started for question: {question[:50]}...")
            
            # Initialize state
            initial_state: AgentState = {
                "question": question,
                "user_id": user_id,
                "next_agent": None,
                "retrieved_documents": [],
                "conversation_history": [],
                "user_context": {},
                "answer": "",
                "source": "",
                "confidence": 0.0,
                "timestamp": "",
                "agent_path": []
            }
            
            # Run workflow
            final_state = self.app.invoke(initial_state)
            
            logger.info(
                f"Workflow completed. Path: {' -> '.join(final_state.get('agent_path', []))}"
            )
            
            return final_state
            
        except Exception as e:
            logger.error(f"Workflow error: {str(e)}")
            return {
                "question": question,
                "answer": f"Error processing request: {str(e)}",
                "error": str(e),
                "agent_path": []
            }
    
    async def run_async(self, question: str, user_id: str = "anonymous") -> Dict[str, Any]:
        """
        Execute workflow asynchronously
        
        Args:
            question: User question
            user_id: User identifier
            
        Returns:
            Final state with answer
        """
        try:
            logger.info(f"Async workflow started for: {question[:50]}...")
            
            # Initialize state
            initial_state: AgentState = {
                "question": question,
                "user_id": user_id,
                "next_agent": None,
                "retrieved_documents": [],
                "conversation_history": [],
                "user_context": {},
                "answer": "",
                "source": "",
                "confidence": 0.0,
                "timestamp": "",
                "agent_path": []
            }
            
            # Run workflow asynchronously
            final_state = await self.app.ainvoke(initial_state)
            
            logger.info(
                f"Async workflow completed. Path: {' -> '.join(final_state.get('agent_path', []))}"
            )
            
            return final_state
            
        except Exception as e:
            logger.error(f"Async workflow error: {str(e)}")
            return {
                "question": question,
                "answer": f"Error processing request: {str(e)}",
                "error": str(e),
                "agent_path": []
            }
    
    def get_workflow_info(self) -> Dict[str, Any]:
        """
        Get workflow information
        
        Returns:
            Workflow metadata
        """
        return {
            "agents": [
                "supervisor",
                "memory",
                "knowledge_agent",
                "policy_agent",
                "faq_agent",
                "synthesizer"
            ],
            "entry_point": "memory",
            "routing": "conditional (supervisor-based)",
            "final_agent": "synthesizer"
        }

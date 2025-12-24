"""
Agent State Management
Defines the state schema for agent communication in LangGraph
"""

from typing import Dict, List, Any, Optional, TypedDict
from datetime import datetime


class AgentState(TypedDict):
    """
    State passed between agents in the workflow
    All agents read from and write to this shared state
    """
    # Input
    question: str
    user_id: Optional[str]
    
    # Routing
    next_agent: Optional[str]
    
    # Context
    retrieved_documents: List[Dict[str, Any]]
    
    # Memory
    conversation_history: List[Dict[str, str]]
    user_context: Dict[str, Any]
    
    # Output
    answer: str
    source: str
    confidence: float
    
    # Metadata
    timestamp: str
    agent_path: List[str]  # Track which agents were used
    
    
class BaseAgent:
    """
    Base class for all agents
    Provides common functionality and interface
    """
    
    def __init__(self, name: str):
        self.name = name
    
    def execute(self, state: AgentState) -> AgentState:
        """
        Execute the agent's logic
        
        Args:
            state: Current workflow state
            
        Returns:
            Updated state
        """
        raise NotImplementedError("Subclasses must implement execute()")
    
    def _add_to_path(self, state: AgentState) -> AgentState:
        """Add this agent to the execution path"""
        if "agent_path" not in state:
            state["agent_path"] = []
        state["agent_path"].append(self.name)
        return state
    
    def _set_timestamp(self, state: AgentState) -> AgentState:
        """Update timestamp"""
        state["timestamp"] = datetime.now().isoformat()
        return state

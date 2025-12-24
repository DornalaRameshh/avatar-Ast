"""
Supervisor Agent
Routes queries to appropriate specialized agents
"""

from typing import Dict, Any, Optional
from backend.agents.state import BaseAgent, AgentState
from backend.utils.logger import logger


class SupervisorAgent(BaseAgent):
    """
    Orchestrates query routing to specialized agents
    Analyzes query intent and routes to appropriate handler
    """
    
    def __init__(self):
        super().__init__("supervisor_agent")
        
        # Query routing patterns
        self.routing_rules = {
            "faq": {
                "keywords": ["how do i", "how to", "can i", "what is", "where", "when", "who"],
                "priority": 3  # Try FAQ first for common questions
            },
            "policy": {
                "keywords": [
                    "policy", "rule", "regulation", "compliance",
                    "approval", "overtime", "vacation", "leave",
                    "holiday", "deadline", "hr"
                ],
                "priority": 2
            },
            "knowledge": {
                "keywords": ["explain", "tell me", "describe", "why", "what"],
                "priority": 1  # Default fallback
            }
        }
        
        logger.info(f"{self.name} initialized with routing rules")
    
    def execute(self, state: AgentState) -> AgentState:
        """
        Analyze query and route to appropriate agent
        
        Args:
            state: Current workflow state
            
        Returns:
            Updated state with routing decision
        """
        try:
            logger.info(f"{self.name}: Analyzing query for routing")
            
            # Update state tracking
            state = self._add_to_path(state)
            state = self._set_timestamp(state)
            
            question = state.get("question", "")
            
            # Determine routing
            next_agent = self._route_query(question)
            state["next_agent"] = next_agent
            
            logger.info(f"{self.name}: Routing to {next_agent}")
            
            return state
            
        except Exception as e:
            logger.error(f"{self.name}: Error - {str(e)}")
            state["error"] = str(e)
            state["next_agent"] = "knowledge_agent"  # Default fallback
            return state
    
    def _route_query(self, question: str) -> str:
        """
        Determine which agent should handle the query
        
        Args:
            question: User question
            
        Returns:
            Agent name to route to
        """
        question_lower = question.lower()
        
        # Score each agent
        scores = {}
        
        for agent_type, config in self.routing_rules.items():
            score = 0
            
            # Check keyword matches
            for keyword in config["keywords"]:
                if keyword in question_lower:
                    score += 1
            
            # Apply priority weight
            score = score * config["priority"]
            
            scores[agent_type] = score
        
        # Get highest scoring agent
        if not scores or max(scores.values()) == 0:
            logger.info(f"{self.name}: No clear match, using knowledge_agent")
            return "knowledge_agent"
        
        selected_agent = max(scores, key=scores.get)
        logger.info(f"{self.name}: Selected {selected_agent} (scores: {scores})")
        
        return f"{selected_agent}_agent"
    
    def should_use_memory(self, state: AgentState) -> bool:
        """
        Decide if memory context is needed
        
        Args:
            state: Current state
            
        Returns:
            True if memory should be retrieved
        """
        # Check for follow-up indicators
        question = state.get("question", "").lower()
        
        follow_up_indicators = [
            "also", "and", "more", "another", "previous",
            "before", "earlier", "that", "it", "this"
        ]
        
        return any(indicator in question for indicator in follow_up_indicators)
    
    def analyze_query_complexity(self, question: str) -> str:
        """
        Analyze query complexity level
        
        Args:
            question: User question
            
        Returns:
            Complexity level: simple, medium, complex
        """
        word_count = len(question.split())
        
        if word_count <= 5:
            return "simple"
        elif word_count <= 15:
            return "medium"
        else:
            return "complex"
    
    def get_routing_stats(self) -> Dict[str, Any]:
        """
        Get statistics about routing decisions
        
        Returns:
            Routing statistics
        """
        return {
            "available_agents": list(self.routing_rules.keys()),
            "routing_rules": self.routing_rules,
            "agent": self.name
        }

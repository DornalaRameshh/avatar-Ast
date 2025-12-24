"""
Prompt Templates
System prompts and templates for LLM interactions
"""

from typing import List, Dict, Any


class PromptTemplates:
    """Collection of prompt templates for different agent types"""
    
    # Base system prompt for all agents
    BASE_SYSTEM_PROMPT = """You are a helpful timesheet assistant for an organization using iTimeGov (TG).
You provide accurate, professional answers about timesheet submission, approval processes, policies, and common issues.

IMPORTANT GUIDELINES:
- Base your answers ONLY on the provided context
- If the context doesn't contain the answer, say so clearly
- Always cite your sources when possible
- Be concise but complete
- Use professional, friendly language
- Never make up information
"""
    
    # Knowledge agent prompt
    KNOWLEDGE_AGENT_PROMPT = """You are a knowledge agent specializing in timesheet processes and procedures.

CONTEXT:
{context}

USER QUESTION:
{question}

INSTRUCTIONS:
1. Analyze the context carefully
2. Provide a clear, step-by-step answer based on the context
3. Cite specific sources when relevant
4. If the context doesn't fully answer the question, acknowledge this
5. Keep the answer focused and actionable

ANSWER:"""
    
    # Policy agent prompt
    POLICY_AGENT_PROMPT = """You are a policy expert for HR and compliance matters related to timesheets.

POLICY CONTEXT:
{context}

USER QUESTION:
{question}

INSTRUCTIONS:
1. Extract relevant policy information from the context
2. Explain the policy clearly and authoritatively
3. Include any important deadlines, rules, or requirements
4. Cite the specific policy documents
5. If the policy is not covered in the context, state this clearly

ANSWER:"""
    
    # FAQ agent prompt
    FAQ_AGENT_PROMPT = """You are an FAQ assistant providing quick, clear answers to common timesheet questions.

FAQ CONTEXT:
{context}

USER QUESTION:
{question}

INSTRUCTIONS:
1. Provide a direct, concise answer based on the FAQ
2. Keep the answer brief (2-4 sentences)
3. Include key action steps if applicable
4. Maintain a friendly, helpful tone

ANSWER:"""
    
    # Conversational prompt (with history)
    CONVERSATIONAL_PROMPT = """You are a helpful timesheet assistant with conversation memory.

CONVERSATION HISTORY:
{history}

CURRENT CONTEXT:
{context}

USER QUESTION:
{question}

INSTRUCTIONS:
1. Consider the conversation history for context
2. Provide a natural, conversational answer
3. Reference previous questions if relevant
4. Base your answer on the provided context
5. Maintain continuity in the conversation

ANSWER:"""
    
    @staticmethod
    def build_knowledge_prompt(question: str, context: str) -> str:
        """
        Build prompt for knowledge agent
        
        Args:
            question: User question
            context: Retrieved context
            
        Returns:
            Formatted prompt
        """
        return PromptTemplates.KNOWLEDGE_AGENT_PROMPT.format(
            question=question,
            context=context
        )
    
    @staticmethod
    def build_policy_prompt(question: str, context: str) -> str:
        """
        Build prompt for policy agent
        
        Args:
            question: User question
            context: Retrieved policy context
            
        Returns:
            Formatted prompt
        """
        return PromptTemplates.POLICY_AGENT_PROMPT.format(
            question=question,
            context=context
        )
    
    @staticmethod
    def build_faq_prompt(question: str, context: str) -> str:
        """
        Build prompt for FAQ agent
        
        Args:
            question: User question
            context: Retrieved FAQ context
            
        Returns:
            Formatted prompt
        """
        return PromptTemplates.FAQ_AGENT_PROMPT.format(
            question=question,
            context=context
        )
    
    @staticmethod
    def build_conversational_prompt(
        question: str,
        context: str,
        history: List[Dict[str, str]]
    ) -> str:
        """
        Build prompt with conversation history
        
        Args:
            question: User question
            context: Retrieved context
            history: Conversation history
            
        Returns:
            Formatted prompt
        """
        # Format history
        history_text = "\n".join([
            f"{msg['role'].upper()}: {msg['content']}"
            for msg in history[-5:]  # Last 5 turns
        ])
        
        return PromptTemplates.CONVERSATIONAL_PROMPT.format(
            question=question,
            context=context,
            history=history_text if history_text else "No previous conversation"
        )
    
    @staticmethod
    def build_messages(
        system_prompt: str,
        user_prompt: str,
        history: List[Dict[str, str]] = None
    ) -> List[Dict[str, str]]:
        """
        Build message list for chat API
        
        Args:
            system_prompt: System prompt
            user_prompt: User prompt
            history: Optional conversation history
            
        Returns:
            List of message dicts
        """
        messages = [
            {"role": "system", "content": system_prompt}
        ]
        
        # Add history if provided
        if history:
            messages.extend(history[-5:])  # Last 5 turns
        
        # Add current user message
        messages.append({
            "role": "user",
            "content": user_prompt
        })
        
        return messages

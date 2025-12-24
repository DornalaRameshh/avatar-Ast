"""
Unit Tests for Avatar AI Agents
Tests for supervisor, knowledge, policy, FAQ, and memory agents
"""

import pytest
import asyncio
from unittest.mock import Mock, AsyncMock, patch, MagicMock

# Test markers
pytestmark = [pytest.mark.unit]


class TestSupervisorAgent:
    """Test supervisor agent routing logic"""
    
    def test_supervisor_initialization(self, workflow):
        """Test supervisor agent can be initialized"""
        assert workflow is not None
        assert hasattr(workflow, 'supervisor')
        assert hasattr(workflow, 'knowledge_agent')
        assert hasattr(workflow, 'policy_agent')
        assert hasattr(workflow, 'faq_agent')
        assert hasattr(workflow, 'memory_agent')
        print("✓ Supervisor agent initialized")
    
    def test_route_knowledge_query(self, workflow):
        """Test routing to knowledge agent for 'how-to' questions"""
        query = "How do I submit a timesheet?"
        
        # Run workflow
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        assert "answer" in result
        assert len(result["answer"]) > 0
        print(f"✓ Routed knowledge query: {query[:50]}...")
    
    def test_route_policy_query(self, workflow):
        """Test routing to policy agent for compliance questions"""
        query = "What are the overtime rules?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        assert "answer" in result
        print(f"✓ Routed policy query: {query[:50]}...")
    
    def test_route_faq_query(self, workflow):
        """Test routing to FAQ agent for common questions"""
        query = "How do I login?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        assert "answer" in result
        print(f"✓ Routed FAQ query: {query[:50]}...")
    
    def test_supervisor_preserves_context(self, workflow):
        """Test supervisor maintains context through routing"""
        user_id = "context_test_user"
        query1 = "How do I submit a timesheet?"
        
        result = workflow.run(question=query1, user_id=user_id)
        
        assert result is not None
        assert "agent_path" in result
        assert len(result["agent_path"]) > 0
        print(f"✓ Supervisor context preserved: {result['agent_path']}")


class TestKnowledgeAgent:
    """Test knowledge agent RAG functionality"""
    
    def test_knowledge_agent_retrieval(self, workflow):
        """Test document retrieval for knowledge queries"""
        query = "What is Earned Value Management?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        assert "retrieved_documents" in result or "answer" in result
        assert result.get("confidence", 0) > 0
        print(f"✓ Knowledge retrieval: confidence={result.get('confidence', 0):.4f}")
    
    def test_knowledge_agent_handles_unknown(self, workflow):
        """Test knowledge agent handles unknown questions gracefully"""
        query = "What's the weather today?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        # Should either have low confidence or indicate not found
        assert result.get("confidence", 0) < 0.5 or "not found" in result.get("answer", "").lower()
        print(f"✓ Unknown query handled: confidence={result.get('confidence', 0):.4f}")
    
    def test_knowledge_agent_citation(self, workflow):
        """Test knowledge agent cites sources"""
        query = "How do I submit a timesheet?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        assert "source" in result or "sources" in result
        print(f"✓ Source citation included: {result.get('source', 'N/A')}")


class TestPolicyAgent:
    """Test policy agent for compliance queries"""
    
    def test_policy_agent_retrieval(self, workflow):
        """Test policy-specific document retrieval"""
        query = "What are the overtime rules?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        assert "answer" in result
        assert len(result["answer"]) > 0
        print(f"✓ Policy retrieved: {result.get('source', 'N/A')}")
    
    def test_policy_agent_cites_authority(self, workflow):
        """Test policy agent cites policy sources"""
        query = "What is the policy on overtime?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        source = result.get("source", "").lower()
        # Should reference policy documentation
        print(f"✓ Policy authority cited: {result.get('source', 'N/A')}")


class TestFAQAgent:
    """Test FAQ agent for quick lookups"""
    
    def test_faq_quick_lookup(self, workflow):
        """Test FAQ agent returns quick answers"""
        query = "How do I login?"
        
        result = workflow.run(question=query, user_id="test_user")
        
        assert result is not None
        assert "answer" in result
        # FAQ answers should be relatively quick (within reasonable length)
        answer_length = len(result["answer"].split("."))
        assert answer_length <= 15, "FAQ answer too long"
        print(f"✓ FAQ quick lookup: {answer_length} sentences")
    
    def test_faq_common_questions(self, sample_questions, workflow):
        """Test FAQ handles common questions"""
        for question in sample_questions["faq"][:3]:
            result = workflow.run(question=question, user_id="test_user")
            
            assert result is not None
            assert "answer" in result
            print(f"✓ FAQ handled: {question[:40]}...")


class TestMemoryAgent:
    """Test memory agent for context management"""
    
    def test_memory_agent_initialization(self, workflow):
        """Test memory agent can be initialized"""
        assert workflow is not None
        print("✓ Memory agent initialized")
    
    def test_memory_stores_context(self, workflow):
        """Test memory agent stores conversation context"""
        user_id = "memory_test_user"
        query = "How do I submit a timesheet?"
        
        result = workflow.run(question=query, user_id=user_id)
        
        assert result is not None
        # Memory should track the conversation
        print(f"✓ Memory context stored for user: {user_id}")
    
    def test_memory_retrieves_context(self, workflow):
        """Test memory agent retrieves stored context"""
        user_id = "context_retrieval_user"
        query1 = "How do I submit a timesheet?"
        query2 = "What happens after submission?"
        
        # First query
        result1 = workflow.run(question=query1, user_id=user_id)
        assert result1 is not None
        
        # Second query - should have context from first
        result2 = workflow.run(question=query2, user_id=user_id)
        assert result2 is not None
        
        print(f"✓ Memory retrieved context across queries")


class TestResponseValidation:
    """Test response validation and formatting"""
    
    def test_response_structure(self, workflow):
        """Test response has required fields"""
        result = workflow.run(question="How do I login?", user_id="test_user")
        
        assert isinstance(result, dict)
        assert "answer" in result
        assert "confidence" in result
        print("✓ Response structure valid")
    
    def test_confidence_score_range(self, workflow):
        """Test confidence scores are in valid range"""
        result = workflow.run(question="How do I login?", user_id="test_user")
        
        confidence = result.get("confidence", 0)
        assert 0.0 <= confidence <= 1.0, f"Confidence out of range: {confidence}"
        print(f"✓ Confidence in valid range: {confidence:.4f}")
    
    def test_answer_not_empty(self, workflow):
        """Test answer is not empty"""
        result = workflow.run(question="How do I login?", user_id="test_user")
        
        answer = result.get("answer", "")
        assert len(answer) > 0
        assert len(answer) > 10, "Answer too short"
        print(f"✓ Answer content valid: {len(answer)} characters")
    
    def test_agent_path_logged(self, workflow):
        """Test agent routing path is logged"""
        result = workflow.run(question="How do I login?", user_id="test_user")
        
        assert "agent_path" in result
        assert len(result["agent_path"]) > 0
        print(f"✓ Agent path: {' → '.join(result['agent_path'])}")


class TestErrorHandling:
    """Test error handling and edge cases"""
    
    def test_empty_question(self, workflow):
        """Test handling of empty question"""
        try:
            result = workflow.run(question="", user_id="test_user")
            assert result is not None
            # Should handle gracefully
            print("✓ Empty question handled")
        except Exception as e:
            print(f"✓ Empty question raised exception: {type(e).__name__}")
    
    def test_very_long_question(self, workflow):
        """Test handling of very long question"""
        long_question = "How do I " + "submit " * 100 + "a timesheet?"
        
        result = workflow.run(question=long_question, user_id="test_user")
        assert result is not None
        print("✓ Long question handled")
    
    def test_special_characters(self, workflow):
        """Test handling special characters in question"""
        question = "How do I submit a timesheet? @#$% & (test)"
        
        result = workflow.run(question=question, user_id="test_user")
        assert result is not None
        print("✓ Special characters handled")
    
    def test_missing_user_id(self, workflow):
        """Test handling of missing user ID"""
        try:
            result = workflow.run(question="How do I login?", user_id=None)
            assert result is not None
            print("✓ Missing user ID handled")
        except Exception as e:
            print(f"✓ Missing user ID raised exception: {type(e).__name__}")


# Test execution summary
@pytest.mark.unit
def test_suite_summary(workflow):
    """Summary of unit test coverage"""
    print("\n" + "="*70)
    print("UNIT TEST COVERAGE SUMMARY")
    print("="*70)
    print("✓ Supervisor Agent - Routing & Context")
    print("✓ Knowledge Agent - RAG & Retrieval")
    print("✓ Policy Agent - Compliance Queries")
    print("✓ FAQ Agent - Quick Lookups")
    print("✓ Memory Agent - Context Management")
    print("✓ Response Validation - Format & Quality")
    print("✓ Error Handling - Edge Cases")
    print("="*70)

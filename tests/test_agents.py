"""
Test script for agent workflow
Tests routing and retrieval functionality
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.agents.workflow import AgentWorkflow
from backend.utils.logger import logger


def test_workflow():
    """Test agent workflow with various questions"""
    
    print("\n" + "="*80)
    print("AGENT WORKFLOW TEST")
    print("="*80 + "\n")
    
    # Initialize workflow
    print("Initializing workflow...")
    workflow = AgentWorkflow()
    
    # Test questions
    test_questions = [
        {
            "question": "How do I submit a timesheet?",
            "expected_agent": "faq_agent",
            "description": "Simple FAQ question"
        },
        {
            "question": "What is the overtime approval policy?",
            "expected_agent": "policy_agent",
            "description": "Policy-related question"
        },
        {
            "question": "Explain the timesheet approval process",
            "expected_agent": "knowledge_agent",
            "description": "General knowledge question"
        },
        {
            "question": "When is the deadline for timesheet submission?",
            "expected_agent": "faq_agent",
            "description": "FAQ about deadlines"
        }
    ]
    
    # Run tests
    results = []
    
    for i, test_case in enumerate(test_questions, 1):
        print(f"\n{'─'*80}")
        print(f"TEST {i}: {test_case['description']}")
        print(f"{'─'*80}")
        print(f"Question: {test_case['question']}")
        print(f"Expected Agent: {test_case['expected_agent']}")
        
        try:
            # Run workflow
            result = workflow.run(
                question=test_case['question'],
                user_id="test_user"
            )
            
            # Extract results
            agent_path = result.get("agent_path", [])
            final_agent = agent_path[-1] if agent_path else "unknown"
            retrieved_docs = result.get("retrieved_documents", [])
            confidence = result.get("confidence", 0.0)
            source = result.get("source", "unknown")
            
            # Display results
            print(f"\n✓ Workflow completed successfully")
            print(f"  Agent Path: {' → '.join(agent_path)}")
            print(f"  Final Agent: {final_agent}")
            print(f"  Documents Retrieved: {len(retrieved_docs)}")
            print(f"  Confidence: {confidence:.4f}")
            print(f"  Source: {source}")
            
            # Show top document
            if retrieved_docs:
                top_doc = retrieved_docs[0]
                print(f"\n  Top Document (score: {top_doc.get('score', 0):.4f}):")
                content = top_doc.get('content', '')[:200]
                print(f"  {content}...")
            
            # Check routing
            routing_correct = final_agent == test_case['expected_agent']
            print(f"\n  Routing: {'✓ CORRECT' if routing_correct else '✗ UNEXPECTED'}")
            
            results.append({
                "test": test_case['description'],
                "success": True,
                "routing_correct": routing_correct,
                "confidence": confidence
            })
            
        except Exception as e:
            print(f"\n✗ Test failed: {str(e)}")
            results.append({
                "test": test_case['description'],
                "success": False,
                "error": str(e)
            })
    
    # Summary
    print(f"\n{'='*80}")
    print("TEST SUMMARY")
    print(f"{'='*80}\n")
    
    successful = sum(1 for r in results if r.get("success", False))
    correct_routing = sum(1 for r in results if r.get("routing_correct", False))
    
    print(f"Total Tests: {len(test_questions)}")
    print(f"Successful: {successful}/{len(test_questions)}")
    print(f"Correct Routing: {correct_routing}/{len(test_questions)}")
    
    avg_confidence = sum(r.get("confidence", 0) for r in results if r.get("success")) / successful if successful > 0 else 0
    print(f"Average Confidence: {avg_confidence:.4f}")
    
    # Workflow info
    print(f"\n{'─'*80}")
    print("WORKFLOW INFO")
    print(f"{'─'*80}\n")
    
    info = workflow.get_workflow_info()
    print(f"Agents: {', '.join(info['agents'])}")
    print(f"Entry Point: {info['entry_point']}")
    print(f"Routing: {info['routing']}")
    
    print(f"\n{'='*80}\n")


if __name__ == "__main__":
    test_workflow()

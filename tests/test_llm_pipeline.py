"""
End-to-End Test with LLM Integration
Tests complete pipeline: retrieval -> LLM -> answer generation
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.agents.workflow import AgentWorkflow
from backend.utils.logger import logger


def test_complete_pipeline():
    """Test complete pipeline with LLM answer generation"""
    
    print("\n" + "="*80)
    print("COMPLETE PIPELINE TEST (with LLM)")
    print("="*80 + "\n")
    
    # Initialize workflow
    print("Initializing workflow with LLM integration...")
    workflow = AgentWorkflow()
    
    # Test questions
    test_questions = [
        {
            "question": "How do I submit a timesheet?",
            "description": "Simple FAQ question",
            "expected_content": ["submit", "timesheet", "button"]
        },
        {
            "question": "What is the overtime approval policy?",
            "description": "Policy question",
            "expected_content": ["approval", "overtime", "manager"]
        },
        {
            "question": "Explain the timesheet approval process step by step",
            "description": "Detailed knowledge question",
            "expected_content": ["approval", "process", "step"]
        }
    ]
    
    # Run tests
    results = []
    
    for i, test_case in enumerate(test_questions, 1):
        print(f"\n{'─'*80}")
        print(f"TEST {i}: {test_case['description']}")
        print(f"{'─'*80}")
        print(f"Question: {test_case['question']}")
        
        try:
            # Run complete workflow
            result = workflow.run(
                question=test_case['question'],
                user_id="test_user"
            )
            
            # Extract results
            agent_path = result.get("agent_path", [])
            answer = result.get("answer", "")
            confidence = result.get("confidence", 0.0)
            source = result.get("source", "unknown")
            validation = result.get("validation", {})
            
            # Display results
            print(f"\n✓ Pipeline completed successfully")
            print(f"\nAgent Path: {' → '.join(agent_path)}")
            print(f"Confidence: {confidence:.4f}")
            print(f"Source: {source}")
            print(f"Validation: {'✓ VALID' if validation.get('valid') else '✗ INVALID'}")
            
            if not validation.get('valid'):
                print(f"Issues: {', '.join(validation.get('issues', []))}")
            
            print(f"\n{'─'*40}")
            print("GENERATED ANSWER:")
            print(f"{'─'*40}")
            print(answer)
            print(f"{'─'*40}")
            print(f"Answer length: {len(answer)} chars")
            
            # Check if expected content is present
            answer_lower = answer.lower()
            content_found = sum(
                1 for keyword in test_case['expected_content']
                if keyword.lower() in answer_lower
            )
            content_score = content_found / len(test_case['expected_content'])
            
            print(f"Content relevance: {content_score:.0%} ({content_found}/{len(test_case['expected_content'])} keywords found)")
            
            results.append({
                "test": test_case['description'],
                "success": True,
                "confidence": confidence,
                "valid": validation.get('valid', False),
                "content_score": content_score,
                "answer_length": len(answer)
            })
            
        except Exception as e:
            print(f"\n✗ Test failed: {str(e)}")
            logger.error(f"Test {i} error: {str(e)}", exc_info=True)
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
    valid = sum(1 for r in results if r.get("valid", False))
    
    print(f"Total Tests: {len(test_questions)}")
    print(f"Successful: {successful}/{len(test_questions)}")
    print(f"Valid Responses: {valid}/{successful}")
    
    if successful > 0:
        avg_confidence = sum(r.get("confidence", 0) for r in results if r.get("success")) / successful
        avg_content = sum(r.get("content_score", 0) for r in results if r.get("success")) / successful
        avg_length = sum(r.get("answer_length", 0) for r in results if r.get("success")) / successful
        
        print(f"\nAverage Confidence: {avg_confidence:.4f}")
        print(f"Average Content Relevance: {avg_content:.0%}")
        print(f"Average Answer Length: {avg_length:.0f} chars")
    
    # Workflow info
    print(f"\n{'─'*80}")
    print("WORKFLOW INFO")
    print(f"{'─'*80}\n")
    
    info = workflow.get_workflow_info()
    print(f"Agents: {', '.join(info['agents'])}")
    print(f"Entry Point: {info['entry_point']}")
    print(f"Final Agent: {info['final_agent']}")
    print(f"Routing: {info['routing']}")
    
    print(f"\n{'='*80}\n")


if __name__ == "__main__":
    test_complete_pipeline()

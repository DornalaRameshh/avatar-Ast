"""
Test with new comprehensive app documentation
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.agents.workflow import AgentWorkflow

def main():
    print("\n" + "="*80)
    print("TESTING WITH NEW COMPREHENSIVE APP DOCUMENTATION")
    print("="*80 + "\n")
    
    workflow = AgentWorkflow()
    
    # Test questions from the new documentation
    test_questions = [
        "How do I submit a timesheet?",
        "What is Earned Value Management?",
        "Can I edit a submitted timesheet?",
        "What are the different user roles in iTimeGov?",
        "How do I create a project baseline?"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{'─'*80}")
        print(f"QUESTION {i}: {question}")
        print(f"{'─'*80}")
        
        result = workflow.run(question=question, user_id="test_user")
        
        agent_path = ' → '.join(result.get('agent_path', []))
        confidence = result.get('confidence', 0)
        answer = result.get('answer', 'No answer')
        
        print(f"\nAgent Path: {agent_path}")
        print(f"Confidence: {confidence:.4f}")
        print(f"\nAnswer:\n{answer}")
        print(f"\n{'─'*80}")

if __name__ == "__main__":
    main()

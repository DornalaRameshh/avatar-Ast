"""
Simple LLM test - single question
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.agents.workflow import AgentWorkflow

def main():
    print("\nInitializing workflow...")
    workflow = AgentWorkflow()
    
    print("\nRunning query: 'How do I submit a timesheet?'\n")
    result = workflow.run(
        question="How do I submit a timesheet?",
        user_id="test_user"
    )
    
    print("\n" + "="*80)
    print("RESULT")
    print("="*80)
    print(f"\nAgent Path: {' -> '.join(result.get('agent_path', []))}")
    print(f"Confidence: {result.get('confidence', 0):.4f}")
    print(f"Source: {result.get('source', 'N/A')}")
    
    validation = result.get('validation', {})
    print(f"Valid: {validation.get('valid', False)}")
    if not validation.get('valid'):
        print(f"Issues: {validation.get('issues', [])}")
    
    print(f"\n{'─'*80}")
    print("ANSWER:")
    print(f"{'─'*80}")
    print(result.get('answer', 'No answer generated'))
    print(f"{'─'*80}\n")

if __name__ == "__main__":
    main()

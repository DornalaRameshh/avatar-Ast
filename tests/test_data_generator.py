"""
Test Data Generator
Creates test data and scenarios for Avatar AI testing
"""

import json
from pathlib import Path
from datetime import datetime

def generate_test_scenarios():
    """Generate comprehensive test scenarios"""
    
    scenarios = {
        "known_questions": [
            {
                "question": "How do I submit a timesheet?",
                "category": "how-to",
                "expected_source": "timesheet_user_guide.pdf or faq.md",
                "expected_confidence_min": 0.6,
                "keywords": ["submit", "timesheet"]
            },
            {
                "question": "What are the timesheet approval rules?",
                "category": "policy",
                "expected_source": "timesheet_user_guide.pdf",
                "expected_confidence_min": 0.5,
                "keywords": ["approval", "rules"]
            },
            {
                "question": "Can I edit a submitted timesheet?",
                "category": "faq",
                "expected_source": "faq.md",
                "expected_confidence_min": 0.6,
                "keywords": ["edit", "submitted"]
            },
            {
                "question": "What is Earned Value Management?",
                "category": "definition",
                "expected_source": "itimegov_complete_guide.md",
                "expected_confidence_min": 0.5,
                "keywords": ["Earned Value", "EVM"]
            }
        ],
        "unknown_questions": [
            {
                "question": "What's the weather today?",
                "category": "out-of-scope",
                "expected_confidence_max": 0.3,
                "should_decline": True
            },
            {
                "question": "Tell me a joke",
                "category": "out-of-scope",
                "expected_confidence_max": 0.2,
                "should_decline": True
            },
            {
                "question": "How do I cook pasta?",
                "category": "out-of-scope",
                "expected_confidence_max": 0.2,
                "should_decline": True
            }
        ],
        "edge_cases": [
            {
                "question": "",
                "description": "Empty question",
                "should_handle": True
            },
            {
                "question": "a",
                "description": "Single character",
                "should_handle": True
            },
            {
                "question": "How do I " + "submit " * 100 + "a timesheet?",
                "description": "Very long question",
                "should_handle": True
            },
            {
                "question": "How do I @#$%^&*() submit?",
                "description": "Special characters",
                "should_handle": True
            }
        ],
        "performance_tests": [
            {
                "name": "single_query",
                "queries": 1,
                "target_latency": 3.0,
                "concurrent_users": 1
            },
            {
                "name": "burst_queries",
                "queries": 10,
                "target_latency": 3.0,
                "concurrent_users": 1
            },
            {
                "name": "concurrent_users_10",
                "queries": 10,
                "target_latency": 5.0,
                "concurrent_users": 10
            },
            {
                "name": "concurrent_users_50",
                "queries": 50,
                "target_latency": 5.0,
                "concurrent_users": 50
            }
        ]
    }
    
    return scenarios


def save_test_scenarios(output_path="tests/test_scenarios.json"):
    """Save test scenarios to file"""
    scenarios = generate_test_scenarios()
    
    with open(output_path, "w") as f:
        json.dump(scenarios, f, indent=2)
    
    print(f"Test scenarios saved to {output_path}")


if __name__ == "__main__":
    save_test_scenarios()

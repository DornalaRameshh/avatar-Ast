"""
Conftest - Pytest configuration and fixtures for Avatar AI tests
Provides test fixtures, markers, and shared test data
"""

import pytest
import asyncio
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from backend.config.settings import Settings
from backend.services.vector_store import VectorStore
from backend.services.llm_service import LLMService
from backend.agents.workflow import AgentWorkflow


@pytest.fixture(scope="session")
def event_loop():
    """Create event loop for async tests"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
def settings():
    """Get application settings"""
    return Settings()


@pytest.fixture(scope="session")
def vector_store():
    """Initialize vector store"""
    return VectorStore()


@pytest.fixture(scope="session")
def llm_service():
    """Initialize LLM service"""
    try:
        return LLMService()
    except Exception as e:
        print(f"Warning: LLM service initialization failed: {e}")
        return None


@pytest.fixture(scope="session")
def workflow():
    """Initialize agent workflow"""
    return AgentWorkflow()


@pytest.fixture(scope="function")
def sample_questions():
    """Common test questions"""
    return {
        "known": [
            "How do I submit a timesheet?",
            "What are the timesheet approval rules?",
            "Can I edit a submitted timesheet?",
            "What is Earned Value Management?",
        ],
        "unknown": [
            "What's the weather today?",
            "Tell me a joke",
            "How do I cook pasta?",
        ],
        "ambiguous": [
            "Tell me about approval",
            "What's the process?",
            "How do I do that?",
        ],
        "policy": [
            "What are overtime rules?",
            "What's the overtime policy?",
            "Can I work overtime?",
        ],
        "faq": [
            "How do I reset my password?",
            "How do I login?",
            "What if I forget my password?",
        ]
    }


@pytest.fixture(scope="function")
def mock_documents():
    """Mock documents for testing"""
    return [
        {
            "id": "doc_001",
            "content": "To submit a timesheet, log in to the system and click the Submit button.",
            "metadata": {
                "source": "timesheet_user_guide.pdf",
                "category": "faq",
                "section": "Submission"
            }
        },
        {
            "id": "doc_002",
            "content": "Timesheets must be submitted by Friday 5 PM. Your manager will review and approve.",
            "metadata": {
                "source": "timesheet_user_guide.pdf",
                "category": "guide",
                "section": "Approval Process"
            }
        },
        {
            "id": "doc_003",
            "content": "Earned Value Management is a technique for measuring project performance.",
            "metadata": {
                "source": "itimegov_complete_guide.md",
                "category": "guide",
                "section": "EVM"
            }
        }
    ]


@pytest.fixture(scope="function")
def expected_responses():
    """Expected response patterns"""
    return {
        "known_question": {
            "should_have": ["answer", "confidence", "source"],
            "confidence_range": (0.5, 1.0),
            "min_length": 50
        },
        "unknown_question": {
            "should_contain": ["don't know", "not found", "not in"],
            "confidence_range": (0.0, 0.3),
        },
        "policy_question": {
            "should_mention_policy": True,
            "confidence_range": (0.4, 1.0),
        }
    }


# Markers for test categorization
def pytest_configure(config):
    """Register custom markers"""
    config.addinivalue_line("markers", "unit: unit tests")
    config.addinivalue_line("markers", "integration: integration tests")
    config.addinivalue_line("markers", "performance: performance tests")
    config.addinivalue_line("markers", "slow: slow tests")
    config.addinivalue_line("markers", "requires_api: requires API keys")

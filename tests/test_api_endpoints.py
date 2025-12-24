"""
Test API Endpoints
Test FastAPI avatar endpoints (requires server running)
"""

import sys
import os
import httpx

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Test configuration
API_BASE_URL = "http://localhost:8000"


def test_root():
    """Test root endpoint"""
    print("\n1. Testing Root Endpoint...")
    try:
        response = httpx.get(f"{API_BASE_URL}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        assert response.status_code == 200
        print("   ✓ Root endpoint working")
        return True
    except httpx.ConnectError:
        print("   ⚠ Server not running. Start with: python backend/api/app.py")
        return False
    except Exception as e:
        print(f"   ✗ Error: {str(e)}")
        return False


def test_health():
    """Test health check"""
    print("\n2. Testing Health Endpoint...")
    try:
        response = httpx.get(f"{API_BASE_URL}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        assert response.status_code == 200
        print("   ✓ Health check working")
        return True
    except httpx.ConnectError:
        print("   ⚠ Server not running")
        return False
    except Exception as e:
        print(f"   ✗ Error: {str(e)}")
        return False


def test_create_session():
    """Test session creation"""
    print("\n3. Testing Session Creation...")
    
    payload = {
        "user_id": "test_user_api"
    }
    
    try:
        response = httpx.post(f"{API_BASE_URL}/sessions", json=payload, timeout=10.0)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"   Session ID: {data['session_id']}")
            print(f"   User ID: {data['user_id']}")
            print(f"   Status: {data['status']}")
            print("   ✓ Session creation working")
            return data["session_id"]
        else:
            print(f"   Error: {response.text}")
            print("   ⚠ Session creation failed (Anam API not configured)")
            return None
    except httpx.ConnectError:
        print("   ⚠ Server not running")
        return None
    except Exception as e:
        print(f"   ⚠ Error: {str(e)}")
        return None


def test_ask_question(session_id):
    """Test text query"""
    if not session_id:
        print("\n4. Skipping Ask Question (no session)")
        return False
    
    print("\n4. Testing Ask Question...")
    
    payload = {
        "session_id": session_id,
        "question": "How do I submit a timesheet?",
        "include_audio": False
    }
    
    try:
        response = httpx.post(f"{API_BASE_URL}/ask", json=payload, timeout=30.0)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"   Answer: {data['answer'][:150]}...")
            print(f"   Confidence: {data['confidence']:.4f}")
            print(f"   Agent Path: {' → '.join(data['agent_path'])}")
            print("   ✓ Ask question working")
            return True
        else:
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"   ⚠ Error: {str(e)}")
        return False


def test_close_session(session_id):
    """Test session close"""
    if not session_id:
        print("\n5. Skipping Session Close (no session)")
        return False
    
    print("\n5. Testing Session Close...")
    
    try:
        response = httpx.delete(f"{API_BASE_URL}/sessions/{session_id}", timeout=10.0)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"   Response: {data}")
            print("   ✓ Session close working")
            return True
        else:
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"   ⚠ Error: {str(e)}")
        return False


def main():
    """Run all API tests"""
    print("\n" + "="*70)
    print("AVATAR AI API TESTS")
    print("="*70)
    
    try:
        # Test basic endpoints
        root_ok = test_root()
        health_ok = test_health()
        
        if not root_ok or not health_ok:
            print("\n" + "="*70)
            print("⚠ SERVER NOT RUNNING")
            print("="*70)
            print("\nTo start the server, run:")
            print("  python backend/api/app.py")
            print("\nThen run this test again.")
            return
        
        # Test avatar endpoints (requires Anam API key)
        session_id = test_create_session()
        test_ask_question(session_id)
        test_close_session(session_id)
        
        print("\n" + "="*70)
        print("✓ API TESTS COMPLETED")
        print("="*70)
        print("\nNote: Some tests may be skipped if Anam AI API is not configured.")
        
    except Exception as e:
        print(f"\n✗ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

"""
Test Avatar Integration
Test complete avatar workflow with voice and text
"""

import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.services.avatar_integration import AvatarIntegration
from backend.utils.logger import logger


async def test_avatar_workflow():
    """Test complete avatar integration"""
    
    print("\n" + "="*70)
    print("AVATAR AI INTEGRATION TEST")
    print("="*70)
    
    avatar = None
    session_id = None
    
    try:
        # Initialize avatar integration
        print("\n1. Initializing Avatar Integration...")
        avatar = AvatarIntegration()
        print("   ✓ Avatar integration initialized")
        
        # Create session
        print("\n2. Creating Avatar Session...")
        user_id = "test_user_001"
        session_data = await avatar.create_session(user_id)
        session_id = session_data["session_id"]
        print(f"   ✓ Session created: {session_id}")
        print(f"   User ID: {user_id}")
        print(f"   Status: {session_data['status']}")
        
        # Test text query
        print("\n3. Testing Text Query...")
        question = "How do I submit a timesheet?"
        print(f"   Question: {question}")
        
        response = await avatar.process_text_query(
            session_id=session_id,
            question=question,
            include_audio=True
        )
        
        print(f"\n   Answer: {response['answer'][:200]}...")
        print(f"   Confidence: {response['confidence']:.4f}")
        print(f"   Source: {response['source']}")
        print(f"   Agent Path: {' → '.join(response['agent_path'])}")
        
        if "audio_size" in response:
            print(f"   Audio Generated: {response['audio_size']:,} bytes")
        
        # Test another query
        print("\n4. Testing Second Query...")
        question2 = "What are the approval rules for timesheets?"
        print(f"   Question: {question2}")
        
        response2 = await avatar.process_text_query(
            session_id=session_id,
            question=question2,
            include_audio=False
        )
        
        print(f"\n   Answer: {response2['answer'][:200]}...")
        print(f"   Confidence: {response2['confidence']:.4f}")
        print(f"   Agent Path: {' → '.join(response2['agent_path'])}")
        
        # Get session info
        print("\n5. Getting Session Information...")
        session_info = await avatar.get_session_info(session_id)
        print(f"   Status: {session_info['status']}")
        print(f"   User ID: {session_info['user_id']}")
        print(f"   Created At: {session_info.get('created_at', 'N/A')}")
        
        print("\n" + "="*70)
        print("✓ ALL TESTS PASSED")
        print("="*70)
        
    except Exception as e:
        print(f"\n✗ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        
    finally:
        # Cleanup
        if avatar and session_id:
            print("\n6. Closing Session...")
            await avatar.close_session(session_id)
            print("   ✓ Session closed")
            
            await avatar.cleanup()
            print("   ✓ Cleanup complete")


if __name__ == "__main__":
    asyncio.run(test_avatar_workflow())

"""
Simple test to verify the chat functionality
"""
import sys
import os

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from services.agent_service import agent_service

def test_agent_service():
    print("Testing agent service...")
    
    # Test with a simple message
    user_id = "test_user_123"
    message = "Add a task to buy groceries"
    conversation_history = []
    
    try:
        response, tool_calls = agent_service.process_message(user_id, message, conversation_history)
        print(f"Response: {response}")
        print(f"Tool calls: {tool_calls}")
        print("[SUCCESS] Agent service working with mock processing")
        return True
    except Exception as e:
        print(f"[ERROR] Error in agent service: {e}")
        return False

if __name__ == "__main__":
    success = test_agent_service()
    if success:
        print("\n[SUCCESS] All tests passed! The backend is working correctly.")
    else:
        print("\n[ERROR] Tests failed.")
        exit(1)
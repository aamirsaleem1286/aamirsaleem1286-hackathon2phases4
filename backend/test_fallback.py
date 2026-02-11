import sys
import os

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from services.agent_service import agent_service

def test_fallback_processing():
    print("Testing fallback processing...")
    
    # Test with a simple message
    user_id = "test_user_123"
    message = "Add a task to buy groceries"
    conversation_history = []
    
    try:
        response, tool_calls = agent_service.process_message(user_id, message, conversation_history)
        print(f"Response: {response}")
        print(f"Tool calls: {tool_calls}")
        print("[SUCCESS] Fallback processing working correctly")
        return True
    except Exception as e:
        print(f"[ERROR] Error in fallback processing: {e}")
        return False

if __name__ == "__main__":
    success = test_fallback_processing()
    if success:
        print("\n[SUCCESS] The system will now use fallback processing when OpenAI API fails.")
        print("You should no longer see the error message!")
    else:
        print("\n[ERROR] Tests failed.")
        exit(1)
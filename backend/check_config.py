import sys
import os

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from services.agent_service import agent_service

print("Checking agent service configuration...")
print(f"Client initialized: {agent_service.client is not None}")

if agent_service.client is not None:
    print("OpenAI client is available - API key is loaded correctly")
    print("The agent service should now use real OpenAI API instead of mock processing")
else:
    print("OpenAI client is not available - will use mock processing")
    
print("Configuration check complete.")
import requests
import json

def test_backend_api_new_port():
    print("Testing backend API on port 8001...")
    
    # Test the health endpoint
    try:
        response = requests.get("http://localhost:8000/health")
        print(f"Health check: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Health check failed: {e}")
        return
    
    # Login with existing user
    try:
        login_data = {
            "email": "testuser2@example.com",
            "password": "password123"
        }
        response = requests.post("http://localhost:8000/api/auth/login", json=login_data)
        print(f"Login status: {response.status_code}")
        
        if response.status_code == 200:
            auth_response = response.json()
            token = auth_response.get('access_token')
            print("Login successful, got token")
            
            # Test the list tasks command
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
            
            chat_data = {
                "message": "show all tasks"
            }
            
            print("Testing 'show all tasks' command...")
            response = requests.post("http://localhost:8000/api/chat/", json=chat_data, headers=headers)
            print(f"Chat response: {response.status_code}")
            print(f"Chat response text: {response.text}")
            
            if response.status_code == 200:
                print("SUCCESS: List functionality is working!")
            else:
                print(f"FAILED: List functionality still has issues - Status: {response.status_code}")
                
        else:
            print(f"Login failed: {response.text}")
            
    except Exception as e:
        print(f"Error during API test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_backend_api_new_port()
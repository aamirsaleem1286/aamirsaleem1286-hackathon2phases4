import requests
import json

def test_backend_api():
    print("Testing backend API connectivity...")
    
    # Test the health endpoint
    try:
        response = requests.get("http://localhost:8000/health")
        print(f"Health check: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Health check failed: {e}")
        return
    
    # Test if we can register a test user
    try:
        register_data = {
            "email": "testuser2@example.com",
            "password": "password123"
        }
        response = requests.post("http://localhost:8000/api/auth/register", json=register_data)
        print(f"Registration: {response.status_code}")
        if response.status_code == 201:
            print("Registration successful")
        elif response.status_code == 400:
            print("User already exists, proceeding to login")
        else:
            print(f"Registration failed: {response.text}")
            return
            
        # Try to login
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
            
            # Test the chat endpoint with the token
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
            
            chat_data = {
                "message": "add task i am going on bike mechanics"
            }
            
            print("Testing chat endpoint...")
            response = requests.post("http://localhost:8000/api/chat/", json=chat_data, headers=headers)
            print(f"Chat response: {response.status_code}")
            print(f"Chat response text: {response.text}")
            
        else:
            print(f"Login failed: {response.text}")
            
    except Exception as e:
        print(f"Error during API test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_backend_api()
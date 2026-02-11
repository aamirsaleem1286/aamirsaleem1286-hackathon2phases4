import requests
import json

def test_chat_functionality():
    # The server is running on port 8000 based on our netstat check
    url = "http://127.0.0.1:8000/api/chat/"
    
    # Since we need authentication, let's first try to register/login to get a token
    # First, let's try to register a test user
    register_url = "http://127.0.0.1:8000/api/auth/register"
    
    # Register a test user
    register_data = {
        "email": "test@example.com",
        "password": "password123"
    }
    
    print("Attempting to register a test user...")
    try:
        register_response = requests.post(register_url, json=register_data)
        print(f"Register status: {register_response.status_code}")
        
        if register_response.status_code == 200:
            print("Registration successful!")
            auth_data = register_response.json()
            token = auth_data.get('access_token')
        else:
            print(f"Registration failed: {register_response.text}")
            
            # Try logging in instead if user already exists
            login_url = "http://127.0.0.1:8000/api/auth/login"
            login_response = requests.post(login_url, json=register_data)
            print(f"Login status: {login_response.status_code}")
            
            if login_response.status_code == 200:
                auth_data = login_response.json()
                token = auth_data.get('access_token')
                print("Login successful!")
            else:
                print(f"Login failed: {login_response.text}")
                return
    
        # Now test the chat endpoint with the token
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }
        
        chat_data = {
            "message": "Add a task to buy groceries"
        }
        
        print(f"\nSending chat request: {chat_data}")
        response = requests.post(url, json=chat_data, headers=headers)
        
        print(f"Chat response status: {response.status_code}")
        print(f"Chat response: {response.text}")
        
        if response.status_code == 200:
            response_data = response.json()
            print(f"\nParsed response: {json.dumps(response_data, indent=2)}")
        else:
            print(f"\nError: Status code {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("Could not connect to the server. Make sure the backend is running on port 8000.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    test_chat_functionality()
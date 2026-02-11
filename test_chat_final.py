import requests
import json

def test_chat_functionality():
    # First, let's try to register a test user
    register_url = "http://127.0.0.1:8000/api/auth/register"
    
    register_data = {
        "email": "testuser@example.com",
        "password": "password123"
    }
    
    print("Attempting to register a test user...")
    try:
        register_response = requests.post(register_url, json=register_data)
        print(f"Register status: {register_response.status_code}")
        
        if register_response.status_code == 201:
            print("Registration successful!")
            auth_data = register_response.json()
            print(f"Registered user: {auth_data}")
        elif register_response.status_code == 400:
            print("User already exists, proceeding to login...")
        else:
            print(f"Registration failed: {register_response.text}")
            return
            
        # Now try to log in
        login_url = "http://127.0.0.1:8000/api/auth/login"
        login_data = {
            "email": "testuser@example.com",
            "password": "password123"
        }
        
        login_response = requests.post(login_url, json=login_data)
        print(f"Login status: {login_response.status_code}")
        
        if login_response.status_code == 200:
            auth_data = login_response.json()
            token = auth_data.get('access_token')
            print("Login successful!")
            
            # Now test the chat endpoint with the token
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
            
            chat_url = "http://127.0.0.1:8000/api/chat/"
            chat_data = {
                "message": "Add a task to buy groceries"
            }
            
            print(f"\nSending chat request: {chat_data}")
            response = requests.post(chat_url, json=chat_data, headers=headers)
            
            print(f"Chat response status: {response.status_code}")
            print(f"Chat response: {response.text}")
            
            if response.status_code == 200:
                response_data = response.json()
                print(f"\nParsed response: {json.dumps(response_data, indent=2)}")
                print("\nSUCCESS: The chat functionality is working!")
            else:
                print(f"\nError: Status code {response.status_code}")
                print("This might indicate an issue with the agent service or database.")
        else:
            print(f"Login failed: {login_response.text}")
            
    except requests.exceptions.ConnectionError:
        print("Could not connect to the server. Make sure the backend is running on port 8000.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    test_chat_functionality()
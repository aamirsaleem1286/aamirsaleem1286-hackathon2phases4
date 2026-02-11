import requests
import json

def test_login_and_basic_functionality():
    base_url = "http://127.0.0.1:8000"
    
    # Login with the corrected credentials
    login_url = f"{base_url}/api/auth/login"
    login_data = {
        "email": "test@example.com",
        "password": "password123"
    }
    
    print("Attempting to log in with test@example.com...")
    login_response = requests.post(login_url, json=login_data)
    print(f"Login status: {login_response.status_code}")
    
    if login_response.status_code == 200:
        auth_data = login_response.json()
        token = auth_data.get('access_token')
        print("Login successful!")
        
        # Now test the chat endpoint with the token
        chat_url = f"{base_url}/api/chat/"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }

        # Test adding a task
        chat_data = {
            "message": "Add a task to buy milk"
        }

        print(f"\nSending chat request to add task: {chat_data}")
        response = requests.post(chat_url, json=chat_data, headers=headers)
        print(f"Chat response status: {response.status_code}")
        print(f"Chat response: {response.text}")

        if response.status_code == 200:
            response_data = response.json()
            print(f"\nParsed response: {json.dumps(response_data, indent=2)}")
            
            # Test listing tasks
            list_data = {
                "message": "List all tasks"
            }

            print(f"\nSending list request: {list_data}")
            list_response = requests.post(chat_url, json=list_data, headers=headers)

            print(f"List response status: {list_response.status_code}")
            if list_response.status_code == 200:
                list_response_data = list_response.json()
                print(f"\nParsed list response: {json.dumps(list_response_data, indent=2)}")
            else:
                print(f"List request failed: {list_response.text}")
        else:
            print(f"Add task request failed: {response.text}")
    else:
        print(f"Login failed: {login_response.text}")

if __name__ == "__main__":
    test_login_and_basic_functionality()
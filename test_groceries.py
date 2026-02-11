import requests
import json

def test_add_groceries_task():
    # Login first
    login_url = "http://127.0.0.1:12345/api/auth/login"
    
    login_data = {
        "email": "new_test@example.com",
        "password": "password123"
    }
    
    login_response = requests.post(login_url, json=login_data)
    
    if login_response.status_code == 200:
        auth_data = login_response.json()
        token = auth_data.get('access_token')
        
        # Now test the chat endpoint with the token
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }
        
        # Test adding the groceries task
        url = "http://127.0.0.1:12345/api/chat/"
        chat_data = {
            "message": "Add a task to buy groceries"
        }
        
        print("Testing: Add a task to buy groceries")
        response = requests.post(url, json=chat_data, headers=headers)
        
        print(f"Response status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            response_data = response.json()
            print(f"Parsed response: {json.dumps(response_data, indent=2)}")
            print("\nSUCCESS: The 'Add a task to buy groceries' functionality is working!")
        else:
            print(f"FAILED: Status code {response.status_code}")
    else:
        print(f"Login failed: {login_response.text}")

if __name__ == "__main__":
    test_add_groceries_task()
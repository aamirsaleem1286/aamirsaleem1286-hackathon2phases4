import requests
import json

def test_list_tasks():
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
        
        # Test listing tasks specifically
        url = "http://127.0.0.1:12345/api/chat/"
        chat_data = {
            "message": "List all tasks"
        }
        
        print("Testing list tasks...")
        response = requests.post(url, json=chat_data, headers=headers)
        
        print(f"Response status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 500:
            print("\nThe server had an internal error. Let's try to see what's in the database directly.")
            
            # Let's also try to add another task to make sure add_task still works
            add_data = {
                "message": "Add another task to call mom"
            }
            
            print("\nTesting add another task...")
            add_response = requests.post(url, json=add_data, headers=headers)
            print(f"Add response status: {add_response.status_code}")
            print(f"Add response: {add_response.text}")
    else:
        print(f"Login failed: {login_response.text}")

if __name__ == "__main__":
    test_list_tasks()
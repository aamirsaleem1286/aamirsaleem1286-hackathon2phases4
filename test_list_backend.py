import requests
import json

def test_list_functionality():
    print("Testing list functionality...")
    
    # Login first
    login_data = {
        "email": "testuser2@example.com",  # Use the test user we know exists
        "password": "password123"
    }
    
    response = requests.post("http://localhost:8000/api/auth/login", json=login_data)
    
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
        print(f"Response status: {response.status_code}")
        print(f"Response text: {response.text}")
        
        if response.status_code == 200:
            print("SUCCESS: List functionality is working!")
        else:
            print("FAILED: List functionality still has issues")
            
        # Also test the 'list all tasks' command
        chat_data = {
            "message": "list all tasks"
        }
        
        print("\nTesting 'list all tasks' command...")
        response = requests.post("http://localhost:8000/api/chat/", json=chat_data, headers=headers)
        print(f"Response status: {response.status_code}")
        print(f"Response text: {response.text}")
        
        if response.status_code == 200:
            print("SUCCESS: Alternative list command is working!")
        else:
            print("FAILED: Alternative list command also has issues")
        
    else:
        print(f"Login failed: {response.text}")

if __name__ == "__main__":
    test_list_functionality()
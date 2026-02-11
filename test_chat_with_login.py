import requests
import json

def test_chat_functionality():
    # The server is running on port 8000 based on our netstat check
    url = "http://127.0.0.1:8000/api/chat/"
    
    # Try logging in with a known user
    login_url = "http://127.0.0.1:8000/api/auth/login"
    
    # Try with test@example.com and a common password
    login_data = {
        "email": "test@example.com",
        "password": "password123"  # Common default password
    }
    
    print("Attempting to log in with test@example.com...")
    try:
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
                
                # Also test listing tasks to see if it worked
                list_data = {
                    "message": "List all tasks"
                }
                
                print(f"\nSending list request: {list_data}")
                list_response = requests.post(url, json=list_data, headers=headers)
                
                print(f"List response status: {list_response.status_code}")
                print(f"List response: {list_response.text}")
                
                if list_response.status_code == 200:
                    list_response_data = list_response.json()
                    print(f"\nParsed list response: {json.dumps(list_response_data, indent=2)}")
            else:
                print(f"\nError: Status code {response.status_code}")
        else:
            print(f"Login failed: {login_response.text}")
            
            # Try with another common password
            login_data["password"] = "password"
            print("\nTrying with password 'password'...")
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
                print(f"Login failed again: {login_response.text}")
                
    except requests.exceptions.ConnectionError:
        print("Could not connect to the server. Make sure the backend is running on port 8000.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    test_chat_functionality()
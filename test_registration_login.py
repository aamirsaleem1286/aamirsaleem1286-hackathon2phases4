import requests
import json

def test_registration_and_login():
    base_url = "http://127.0.0.1:8000"
    
    # Try to register a new user
    register_url = f"{base_url}/api/auth/register"
    register_data = {
        "email": "temp_test@example.com",
        "password": "password123"
    }
    
    print("Attempting to register a new user...")
    register_response = requests.post(register_url, json=register_data)
    print(f"Registration status: {register_response.status_code}")
    print(f"Registration response: {register_response.text}")
    
    if register_response.status_code == 201:
        print("Registration successful!")
        
        # Now try to log in with the same credentials
        login_url = f"{base_url}/api/auth/login"
        login_data = {
            "email": "temp_test@example.com",
            "password": "password123"
        }
        
        print("\nAttempting to log in with the newly registered user...")
        login_response = requests.post(login_url, json=login_data)
        print(f"Login status: {login_response.status_code}")
        print(f"Login response: {login_response.text}")
        
        if login_response.status_code == 200:
            print("Login successful!")
            return True
        else:
            print("Login failed!")
            return False
    else:
        print("Registration failed!")
        # Try to log in anyway to see if the user already exists
        login_url = f"{base_url}/api/auth/login"
        login_data = {
            "email": "temp_test@example.com",
            "password": "password123"
        }
        
        print("\nAttempting to log in (checking if user already exists)...")
        login_response = requests.post(login_url, json=login_data)
        print(f"Login status: {login_response.status_code}")
        print(f"Login response: {login_response.text}")
        return False

if __name__ == "__main__":
    test_registration_and_login()
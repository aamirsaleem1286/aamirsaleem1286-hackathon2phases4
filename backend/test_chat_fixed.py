import requests
import json

# Test the chat endpoint with a proper request structure
def test_chat():
    url = "http://127.0.0.1:8002/api/chat"
    
    # Sample request data
    data = {
        "message": "Add a task to buy groceries"
    }
    
    # Use a valid JWT format (even if fake)
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
    }
    
    print("Testing chat endpoint...")
    print(f"Sending request to: {url}")
    print(f"Headers: {headers}")
    print(f"Data: {json.dumps(data, indent=2)}")
    
    try:
        print("Making request...")
        response = requests.post(url, json=data, headers=headers, timeout=10)  # Add timeout
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("\n[SUCCESS] Chat endpoint is working!")
            try:
                response_json = response.json()
                print(f"Response JSON: {json.dumps(response_json, indent=2)}")
            except:
                print("Could not parse JSON response")
        else:
            print(f"\n[ERROR] Status code {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("\n[TIMEOUT] Request took too long - might be an issue with OpenAI API call")
    except requests.exceptions.ConnectionError:
        print("\n[ERROR] Could not connect to server. Is it running?")
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")

if __name__ == "__main__":
    test_chat()
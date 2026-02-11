import requests
import json

# Test the chat endpoint
def test_chat():
    # Based on the API router, the route should be /api/chat
    url = "http://127.0.0.1:8002/api/chat"
    
    # Sample request data
    data = {
        "message": "Add a task to buy groceries"
    }
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0X3VzZXIiLCJleHAiOjk5OTk5OTk5OTl9.dummy-jwt-token"  # This would be a real JWT in production
    }
    
    print("Testing chat endpoint...")
    print(f"Sending request to: {url}")
    print(f"Data: {json.dumps(data, indent=2)}")
    
    try:
        response = requests.post(url, json=data, headers=headers)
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
            
    except requests.exceptions.ConnectionError:
        print("\n[ERROR] Could not connect to server. Is it running?")
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")

if __name__ == "__main__":
    test_chat()
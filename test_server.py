import requests
import json

def test_server_health():
    try:
        # Test the health endpoint
        response = requests.get("http://127.0.0.1:8000/health")
        print(f"Health check: {response.status_code} - {response.text}")
        
        # Test the root endpoint
        response = requests.get("http://127.0.0.1:8000/")
        print(f"Root endpoint: {response.status_code} - {response.text}")
        
    except Exception as e:
        print(f"Error connecting to server: {e}")

if __name__ == "__main__":
    test_server_health()
"""
Test script for the Todo AI Chatbot
This script tests the main functionality of the chatbot API
"""
import requests
import json
import os
from datetime import datetime

# Configuration
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
TEST_USER_ID = "test_user_123"

def test_chatbot_functionality():
    print("Testing Todo AI Chatbot functionality...\n")
    
    # Test 1: Add a task
    print("Test 1: Adding a task...")
    response = requests.post(
        f"{BACKEND_URL}/api/chat",
        json={
            "message": "Add a task to buy groceries"
        },
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer test-token"  # This would be a real JWT in practice
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Successfully added task. Response: {result['response'][:50]}...")
        conversation_id = result['conversation_id']
    else:
        print(f"✗ Failed to add task. Status: {response.status_code}, Error: {response.text}")
        return False
    
    # Test 2: List tasks
    print("\nTest 2: Listing tasks...")
    response = requests.post(
        f"{BACKEND_URL}/api/chat",
        json={
            "conversation_id": conversation_id,
            "message": "Show me all my tasks"
        },
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer test-token"
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Successfully listed tasks. Response: {result['response'][:50]}...")
    else:
        print(f"✗ Failed to list tasks. Status: {response.status_code}, Error: {response.text}")
        return False
    
    # Test 3: Complete a task
    print("\nTest 3: Completing a task...")
    response = requests.post(
        f"{BACKEND_URL}/api/chat",
        json={
            "conversation_id": conversation_id,
            "message": "Mark task 1 as complete"  # Assuming task 1 exists
        },
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer test-token"
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Successfully completed task. Response: {result['response'][:50]}...")
    else:
        print(f"✗ Failed to complete task. Status: {response.status_code}, Error: {response.text}")
        return False
    
    # Test 4: Add another task with description
    print("\nTest 4: Adding a task with description...")
    response = requests.post(
        f"{BACKEND_URL}/api/chat",
        json={
            "conversation_id": conversation_id,
            "message": "Add a task to call mom and tell her about the party tomorrow"
        },
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer test-token"
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Successfully added task with description. Response: {result['response'][:50]}...")
    else:
        print(f"✗ Failed to add task with description. Status: {response.status_code}, Error: {response.text}")
        return False
    
    # Test 5: Update a task
    print("\nTest 5: Updating a task...")
    response = requests.post(
        f"{BACKEND_URL}/api/chat",
        json={
            "conversation_id": conversation_id,
            "message": "Change task 2 to 'Call mom tonight'"
        },
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer test-token"
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Successfully updated task. Response: {result['response'][:50]}...")
    else:
        print(f"✗ Failed to update task. Status: {response.status_code}, Error: {response.text}")
        return False
    
    # Test 6: List pending tasks
    print("\nTest 6: Listing pending tasks...")
    response = requests.post(
        f"{BACKEND_URL}/api/chat",
        json={
            "conversation_id": conversation_id,
            "message": "What's pending?"
        },
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer test-token"
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Successfully listed pending tasks. Response: {result['response'][:50]}...")
    else:
        print(f"✗ Failed to list pending tasks. Status: {response.status_code}, Error: {response.text}")
        return False
    
    print("\n✓ All tests passed! The chatbot functionality is working correctly.")
    return True

if __name__ == "__main__":
    success = test_chatbot_functionality()
    if not success:
        exit(1)
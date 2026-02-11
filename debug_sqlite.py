#!/usr/bin/env python3
"""
Simple test to check if the database query works with the existing data
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/backend')

import sqlite3

def test_sqlite_directly():
    print("Testing database query directly with sqlite3...")
    
    # Connect to the database directly
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend', 'todo_app.db')
    print(f"Connecting to: {db_path}")
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Test with user_id 15
        user_id = 15
        
        # Execute the query that's causing the issue
        cursor.execute("SELECT * FROM tasks WHERE user_id = ?", (user_id,))
        results = cursor.fetchall()
        
        print(f"Found {len(results)} tasks for user_id {user_id}")
        for row in results:
            print(f"  - Task: {row}")
        
        # Also test with string user_id to see if that's the issue
        print("\nTesting with string user_id 'test_user_123'...")
        cursor.execute("SELECT * FROM tasks WHERE user_id = ?", ('test_user_123',))
        results = cursor.fetchall()
        
        print(f"Found {len(results)} tasks for user_id 'test_user_123'")
        for row in results:
            print(f"  - Task: {row}")
        
        conn.close()
        print("\nDirect SQLite connection works fine!")
        
    except Exception as e:
        print(f"Error with direct SQLite connection: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_sqlite_directly()
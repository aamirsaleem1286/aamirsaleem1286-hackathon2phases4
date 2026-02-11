#!/usr/bin/env python3
"""
Debug script to test the database query that's causing the issue
"""

import sys
import os
import sqlite3
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/backend')

from sqlmodel import create_engine, Session, select
from backend.database.models import Task, User, Conversation, Message
from sqlmodel import SQLModel

# Create engine pointing to the exact database file
db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backend', 'todo_app.db')
database_url = f"sqlite:///{db_path.replace(os.sep, '/')}"  # Ensure forward slashes for URL

print(f"Using database: {database_url}")

# Create a new engine for testing
test_engine = create_engine(database_url)

def test_database_query():
    print("Testing database query...")
    
    # Test with a known valid user_id (like 15 from our test)
    user_id = "15"  # This is how it comes from JWT token (as string)
    
    print(f"Original user_id: {user_id} (type: {type(user_id)})")
    
    try:
        user_id_int = int(user_id)
        print(f"Converted user_id: {user_id_int} (type: {type(user_id_int)})")
    except ValueError as e:
        print(f"Error converting user_id to int: {e}")
        return
    
    with Session(test_engine) as session:
        try:
            # This is the problematic query from execute_list_tasks
            query = select(Task).where(Task.user_id == user_id_int)
            print(f"SQL Query: {query}")
            
            tasks = session.exec(query).all()
            print(f"Found {len(tasks)} tasks")
            
            for task in tasks:
                print(f"  - Task ID: {task.id}, Title: {task.title}, User ID: {task.user_id}")
                
        except Exception as e:
            print(f"Database error: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    test_database_query()
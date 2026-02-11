import sqlite3
import os
from pathlib import Path

# Connect to the database in the backend directory
db_path = Path("D:/Users/Aamir/Desktop/hackathon/hackathon todo list/hackathon 2 phase 2/chatbot/backend/todo_app.db")
print(f"Database path: {db_path.absolute()}")

if db_path.exists():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Check if users table exists
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Tables in database: {[table[0] for table in tables]}")
    
    # Check users
    try:
        cursor.execute("SELECT * FROM users;")
        users = cursor.fetchall()
        print(f"Users in database: {users}")
        
        # Show column names
        cursor.execute("PRAGMA table_info(users);")
        columns = cursor.fetchall()
        print(f"User table structure: {columns}")
    except sqlite3.OperationalError as e:
        print(f"Error querying users table: {e}")
    
    conn.close()
else:
    print("Database file does not exist!")
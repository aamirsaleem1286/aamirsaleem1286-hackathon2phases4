import sqlite3
import bcrypt
from pathlib import Path

# Connect to the database in the backend directory
db_path = Path(r"D:\Users\Aamir\Desktop\hackathon\hackathon todo list\hackathon 2 phase 2\chatbot\backend\todo_app.db")
print(f"Database path: {db_path.absolute()}")

if db_path.exists():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Hash the new password using bcrypt (same as the backend auth utils)
    new_password = "password123"
    salt = bcrypt.gensalt(rounds=12)
    hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), salt).decode('utf-8')
    
    print(f"New password: {new_password}")
    print(f"Hashed password: {hashed_password}")
    
    # Update the password for test@example.com
    cursor.execute("UPDATE users SET password_hash = ? WHERE email = ?", 
                   (hashed_password, 'test@example.com'))
    
    conn.commit()
    rows_affected = cursor.rowcount
    print(f"Rows affected: {rows_affected}")
    
    # Verify the update
    cursor.execute("SELECT email, password_hash FROM users WHERE email = ?", ('test@example.com',))
    result = cursor.fetchone()
    print(f"Updated user: {result}")
    
    conn.close()
    print("Password updated successfully!")
else:
    print("Database file does not exist!")
"""
Database Migration Script for Todo AI Chatbot

This script creates the necessary tables for the application:
- users: User accounts
- tasks: Todo items
- conversations: Chat sessions
- messages: Chat history
"""

import os
import sys
from sqlmodel import SQLModel, create_engine

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.database.models import User, Task, Conversation, Message
from backend.config import settings

def run_migrations():
    print("Running database migrations...")
    
    # Create the database engine
    engine = create_engine(settings.DATABASE_URL, echo=True)
    
    # Create all tables
    SQLModel.metadata.create_all(engine)
    
    print("Database migrations completed successfully!")
    print("Tables created:")
    print("- users")
    print("- tasks")
    print("- conversations") 
    print("- messages")

if __name__ == "__main__":
    run_migrations()
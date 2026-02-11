# Todo AI Chatbot

An AI-powered chatbot for managing todos through natural language using MCP (Model Context Protocol) server architecture and Claude Code and Spec-Kit Plus.

## Features

- Natural language task management (add, list, complete, update, delete tasks)
- Conversational AI interface powered by OpenAI
- MCP server with standardized tools for AI interaction
- Stateless architecture with database persistence
- User authentication and authorization
- Conversation history management
- Responsive web interface

## Architecture

```
┌─────────────────┐     ┌──────────────────────────────────────────────┐     ┌─────────────────┐
│                 │     │              FastAPI Server                   │     │                 │
│                 │     │  ┌────────────────────────────────────────┐  │     │    Neon DB      │
│  ChatKit UI     │────▶│  │         Chat Endpoint                  │  │     │  (PostgreSQL)   │
│  (Frontend)     │     │  │  POST /api/chat                        │  │     │                 │
│                 │     │  └───────────────┬────────────────────────┘  │     │  - tasks        │
│                 │     │                  │                           │     │  - conversations│
│                 │     │                  ▼                           │     │  - messages     │
│                 │     │  ┌────────────────────────────────────────┐  │     │                 │
│                 │◀────│  │      OpenAI Agents SDK                 │  │     │                 │
│                 │     │  │      (Agent + Runner)                  │  │     │                 │
│                 │     │  └───────────────┬────────────────────────┘  │     │                 │
│                 │     │                  │                           │     │                 │
│                 │     │                  ▼                           │     │                 │
│                 │     │  ┌────────────────────────────────────────┐  │────▶│                 │
│                 │     │  │         MCP Server                 │  │     │                 │
│                 │     │  │  (MCP Tools for Task Operations)       │  │◀────│                 │
│                 │     │  └────────────────────────────────────────┘  │     │                 │
└─────────────────┘     └──────────────────────────────────────────────┘     └─────────────────┘
```

## Tech Stack

- **Frontend**: Next.js with React, Tailwind CSS
- **Backend**: Python FastAPI
- **AI Framework**: OpenAI Functions API (simulating Assistant API)
- **MCP Server**: Custom MCP implementation
- **Database**: PostgreSQL (with Neon compatibility)
- **Authentication**: JWT-based with Better Auth
- **ORM**: SQLModel

## Database Models

### Task
- `id`: Primary key
- `user_id`: Foreign key to User
- `title`: Task title
- `description`: Task description
- `completed`: Boolean indicating completion status
- `created_at`: Timestamp
- `updated_at`: Timestamp

### Conversation
- `id`: Primary key
- `user_id`: User identifier
- `created_at`: Timestamp
- `updated_at`: Timestamp

### Message
- `id`: Primary key
- `user_id`: User identifier
- `conversation_id`: Foreign key to Conversation
- `role`: "user" or "assistant"
- `content`: Message content
- `created_at`: Timestamp

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 18+
- PostgreSQL (or Neon account)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.local.example .env.local
   # Edit .env.local with your configuration
   ```

4. Run the development server:
   ```bash
   npm run dev
   ```

### Environment Variables

#### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/todo_db
BETTER_AUTH_SECRET=your-secret-key-here
BETTER_AUTH_URL=http://localhost:3000
JWT_SECRET_KEY=your-jwt-secret-key-here
OPENAI_API_KEY=your-openai-api-key
```

#### Frontend (.env.local)
```
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
NEXT_PUBLIC_OPENAI_DOMAIN_KEY=your-domain-key-here
```

## API Endpoints

### Chat Endpoint
- **POST** `/api/chat`
- Headers: `Authorization: Bearer <jwt_token>`
- Request Body:
  ```json
  {
    "conversation_id": 123, // Optional, creates new if not provided
    "message": "Add a task to buy groceries"
  }
  ```
- Response:
  ```json
  {
    "conversation_id": 123,
    "response": "I've added the task 'Buy groceries' for you.",
    "tool_calls": [
      {
        "tool_name": "add_task",
        "result": {
          "task_id": 5,
          "status": "created",
          "title": "Buy groceries"
        }
      }
    ]
  }
  ```

## MCP Tools

The system exposes the following MCP tools for AI agents:

### add_task
- Creates a new task
- Parameters: `user_id`, `title`, `description`
- Returns: `task_id`, `status`, `title`

### list_tasks
- Retrieves tasks with optional filtering
- Parameters: `user_id`, `status` ("all", "pending", "completed")
- Returns: Array of task objects

### complete_task
- Marks a task as complete
- Parameters: `user_id`, `task_id`
- Returns: `task_id`, `status`, `title`

### delete_task
- Removes a task
- Parameters: `user_id`, `task_id`
- Returns: `task_id`, `status`, `title`

### update_task
- Updates task details
- Parameters: `user_id`, `task_id`, `title`, `description`
- Returns: `task_id`, `status`, `title`

## Natural Language Commands

The chatbot understands commands like:
- "Add a task to buy groceries" → Creates a new task
- "Show me all my tasks" → Lists all tasks
- "What's pending?" → Lists pending tasks
- "Mark task 3 as complete" → Completes task #3
- "Delete the meeting task" → Deletes a task
- "Change task 1 to 'Call mom tonight'" → Updates task #1

## Running Tests

To run the tests:
```bash
cd tests
python test_chatbot.py
```

## Development

The application follows the Agentic Dev Stack workflow:
1. Write spec
2. Generate plan
3. Break into tasks
4. Implement via Claude Code

## Deployment

### Backend
- Deploy the FastAPI application to a cloud platform (AWS, GCP, Azure, etc.)
- Set up a PostgreSQL database (Neon recommended for serverless)
- Configure environment variables

### Frontend
- Deploy the Next.js application to Vercel, Netlify, or similar
- Configure domain allowlist for ChatKit (if using OpenAI's hosted solution)
- Set up environment variables

## License

MIT
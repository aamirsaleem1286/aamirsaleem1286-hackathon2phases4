# API Specification for Todo AI Chatbot

## Overview
REST API for the Todo AI Chatbot application that enables natural language task management.

## Chat Endpoint

### POST /api/{user_id}/chat
Send a message to the AI chatbot and receive a response.

#### Request Parameters
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| user_id | string | Path | Unique identifier for the user |

#### Request Body
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| conversation_id | integer | No | Existing conversation ID (creates new if not provided) |
| message | string | Yes | User's natural language message |

#### Example Request
```json
{
  "conversation_id": 1,
  "message": "Add a task to buy groceries"
}
```

#### Response
| Field | Type | Description |
|-------|------|-------------|
| conversation_id | integer | The conversation ID |
| response | string | AI assistant's response |
| tool_calls | array | List of MCP tools invoked |

#### Example Response
```json
{
  "conversation_id": 1,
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

## Architecture Requirements
- Stateless endpoint: Server holds no state between requests
- Conversation history retrieved from database for context
- All state stored in database
- Ready to handle next request immediately
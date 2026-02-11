# Database Schema Specification

## Overview
Database schema for the Todo AI Chatbot application using SQLModel with PostgreSQL.

## Models

### Task Model
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| id | integer | Auto-generated | Primary key |
| title | string | Yes | Title of the task |
| description | string | No | Detailed description of the task |
| completed | boolean | No | Whether the task is completed (default: false) |
| created_at | timestamp | Auto-generated | Time when task was created |
| updated_at | timestamp | Auto-generated | Time when task was last updated |

### Conversation Model
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| id | integer | Auto-generated | Primary key |
| created_at | timestamp | Auto-generated | Time when conversation was created |
| updated_at | timestamp | Auto-generated | Time when conversation was last updated |

### Message Model
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| user_id | string | Yes | Unique identifier for the user |
| id | integer | Auto-generated | Primary key |
| conversation_id | integer | Yes | Foreign key referencing Conversation.id |
| role | string | Yes | Role of the message sender ("user" or "assistant") |
| content | string | Yes | Content of the message |
| created_at | timestamp | Auto-generated | Time when message was created |

## Relationships
- Conversation has many Messages (one-to-many)
- Messages belong to a Conversation (many-to-one)
- All models are associated with a User via user_id
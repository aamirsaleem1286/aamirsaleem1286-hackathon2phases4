# System Architecture Specification

## Overview
The Todo AI Chatbot follows a stateless microservice architecture with the following components:

```
┌─────────────────┐     ┌──────────────────────────────────────────────┐     ┌─────────────────┐
│                 │     │              FastAPI Server                   │     │                 │
│                 │     │  ┌────────────────────────────────────────┐  │     │                 │
│  ChatKit UI     │────▶│  │         Chat Endpoint                  │  │     │    Neon DB      │
│  (Frontend)     │     │  │  POST /api/chat                        │  │     │  (PostgreSQL)   │
│                 │     │  └───────────────┬────────────────────────┘  │     │                 │
│                 │     │                  │                           │     │  - tasks        │
│                 │     │                  ▼                           │     │  - conversations│
│                 │     │  ┌────────────────────────────────────────┐  │     │  - messages     │
│                 │     │  │      OpenAI Agents SDK                 │  │     │                 │
│                 │◀────│  │      (Agent + Runner)                  │  │     │                 │
│                 │     │  └───────────────┬────────────────────────┘  │     │                 │
│                 │     │                  │                           │     │                 │
│                 │     │                  ▼                           │     │                 │
│                 │     │  ┌────────────────────────────────────────┐  │────▶│                 │
│                 │     │  │         MCP Server                 │  │     │                 │
│                 │     │  │  (MCP Tools for Task Operations)       │  │◀────│                 │
│                 │     │  └────────────────────────────────────────┘  │     │                 │
└─────────────────┘     └──────────────────────────────────────────────┘     └─────────────────┘
```

## Component Specifications

### Frontend
- Technology: OpenAI ChatKit
- Responsibilities:
  - Provide conversational UI for users
  - Send messages to backend API
  - Display AI responses and tool call results

### Backend (FastAPI Server)
- Technology: Python FastAPI
- Responsibilities:
  - Handle HTTP requests from frontend
  - Manage conversation state persistence
  - Interface with OpenAI Agents SDK
  - Route tool calls to MCP server

### OpenAI Agents SDK
- Technology: OpenAI Agents SDK
- Responsibilities:
  - Process natural language input
  - Determine appropriate MCP tools to call
  - Generate human-readable responses
  - Chain multiple tool calls when needed

### MCP Server
- Technology: Official MCP SDK
- Responsibilities:
  - Expose task management operations as standardized tools
  - Interface with database to perform CRUD operations
  - Return structured responses to agent

### Database
- Technology: Neon Serverless PostgreSQL
- Responsibilities:
  - Store task data
  - Maintain conversation history
  - Persist message logs
  - Support user authentication

## State Management
- The system is stateless at the server level
- All conversation state is persisted in the database
- Each API request retrieves necessary context from database
- Allows for horizontal scaling and resilience

## Authentication
- Technology: Better Auth
- Responsibilities:
  - User authentication and authorization
  - Session management
  - Secure access to user data
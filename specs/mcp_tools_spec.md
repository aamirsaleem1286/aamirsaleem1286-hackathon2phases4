# MCP Tools Specification for Todo Management

## Overview
Model Context Protocol (MCP) tools for managing todo tasks. These tools provide a standardized interface for AI agents to interact with the todo management system.

## Tool: add_task
### Purpose
Create a new task in the system

### Parameters
- `user_id` (string, required): Unique identifier for the user
- `title` (string, required): Title of the task
- `description` (string, optional): Detailed description of the task

### Returns
- `task_id` (integer): Unique identifier for the created task
- `status` (string): Status of the operation ("created")
- `title` (string): Title of the created task

### Example Input
```json
{
  "user_id": "ziakhan",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

### Example Output
```json
{
  "task_id": 5,
  "status": "created",
  "title": "Buy groceries"
}
```

## Tool: list_tasks
### Purpose
Retrieve tasks from the system with optional filtering

### Parameters
- `user_id` (string, required): Unique identifier for the user
- `status` (string, optional): Filter tasks by status ("all", "pending", "completed")

### Returns
- Array of task objects with fields: id, title, description, completed

### Example Input
```json
{
  "user_id": "ziakhan",
  "status": "pending"
}
```

### Example Output
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false
  },
  {
    "id": 2,
    "title": "Walk the dog",
    "description": "",
    "completed": false
  }
]
```

## Tool: complete_task
### Purpose
Mark a task as complete

### Parameters
- `user_id` (string, required): Unique identifier for the user
- `task_id` (integer, required): ID of the task to mark as complete

### Returns
- `task_id` (integer): ID of the completed task
- `status` (string): Status of the operation ("completed")
- `title` (string): Title of the completed task

### Example Input
```json
{
  "user_id": "ziakhan",
  "task_id": 3
}
```

### Example Output
```json
{
  "task_id": 3,
  "status": "completed",
  "title": "Call mom"
}
```

## Tool: delete_task
### Purpose
Remove a task from the system

### Parameters
- `user_id` (string, required): Unique identifier for the user
- `task_id` (integer, required): ID of the task to delete

### Returns
- `task_id` (integer): ID of the deleted task
- `status` (string): Status of the operation ("deleted")
- `title` (string): Title of the deleted task

### Example Input
```json
{
  "user_id": "ziakhan",
  "task_id": 2
}
```

### Example Output
```json
{
  "task_id": 2,
  "status": "deleted",
  "title": "Old task"
}
```

## Tool: update_task
### Purpose
Modify task title or description

### Parameters
- `user_id` (string, required): Unique identifier for the user
- `task_id` (integer, required): ID of the task to update
- `title` (string, optional): New title for the task
- `description` (string, optional): New description for the task

### Returns
- `task_id` (integer): ID of the updated task
- `status` (string): Status of the operation ("updated")
- `title` (string): Updated title of the task

### Example Input
```json
{
  "user_id": "ziakhan",
  "task_id": 1,
  "title": "Buy groceries and fruits"
}
```

### Example Output
```json
{
  "task_id": 1,
  "status": "updated",
  "title": "Buy groceries and fruits"
}
```
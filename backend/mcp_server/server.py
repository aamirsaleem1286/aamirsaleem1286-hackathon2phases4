"""
MCP Server Implementation for Todo Management
This server implements the required MCP tools for the AI agent to manage tasks.
"""
import asyncio
from typing import Dict, Any, List
from sqlmodel import Session, select
from mcp.server import Server
from mcp.server.exceptions import McpError
from pydantic import BaseModel

from database.session import engine
from database.models import Task, Conversation, Message


class AddTaskParams(BaseModel):
    user_id: str
    title: str
    description: str = ""


class ListTasksParams(BaseModel):
    user_id: str
    status: str = "all"  # "all", "pending", "completed"


class CompleteTaskParams(BaseModel):
    user_id: str
    task_id: int


class DeleteTaskParams(BaseModel):
    user_id: str
    task_id: int


class UpdateTaskParams(BaseModel):
    user_id: str
    task_id: int
    title: str = None
    description: str = None


class TaskResult(BaseModel):
    task_id: int
    status: str
    title: str


class TaskItem(BaseModel):
    id: int
    title: str
    description: str
    completed: bool


# Initialize MCP Server
server = Server("todo-mcp-server")


@server.tool("add_task")
async def add_task_tool(context, params: AddTaskParams) -> TaskResult:
    """
    Create a new task
    Example Input: {"user_id": "ziakhan", "title": "Buy groceries", "description": "Milk, eggs, bread"}
    Example Output: {"task_id": 5, "status": "created", "title": "Buy groceries"}
    """
    try:
        with Session(engine) as session:
            task = Task(
                user_id=params.user_id,
                title=params.title,
                description=params.description,
                completed=False
            )
            session.add(task)
            session.commit()
            session.refresh(task)
            
            return TaskResult(
                task_id=task.id,
                status="created",
                title=task.title
            )
    except Exception as e:
        raise McpError(f"Failed to add task: {str(e)}")


@server.tool("list_tasks")
async def list_tasks_tool(context, params: ListTasksParams) -> List[TaskItem]:
    """
    Retrieve tasks from the list
    Example Input: {"user_id": "ziakhan", "status": "pending"}
    Example Output: [{"id": 1, "title": "Buy groceries", "completed": false}, ...]
    """
    try:
        with Session(engine) as session:
            query = select(Task).where(Task.user_id == params.user_id)
            
            if params.status == "pending":
                query = query.where(Task.completed == False)
            elif params.status == "completed":
                query = query.where(Task.completed == True)
                
            tasks = session.exec(query).all()
            
            return [TaskItem(
                id=task.id,
                title=task.title,
                description=task.description or "",
                completed=task.completed
            ) for task in tasks]
    except Exception as e:
        raise McpError(f"Failed to list tasks: {str(e)}")


@server.tool("complete_task")
async def complete_task_tool(context, params: CompleteTaskParams) -> TaskResult:
    """
    Mark a task as complete
    Example Input: {"user_id": "ziakhan", "task_id": 3}
    Example Output: {"task_id": 3, "status": "completed", "title": "Call mom"}
    """
    try:
        with Session(engine) as session:
            task = session.get(Task, params.task_id)
            
            if not task or task.user_id != params.user_id:
                raise McpError("Task not found or unauthorized")
                
            task.completed = True
            session.add(task)
            session.commit()
            session.refresh(task)
            
            return TaskResult(
                task_id=task.id,
                status="completed",
                title=task.title
            )
    except Exception as e:
        raise McpError(f"Failed to complete task: {str(e)}")


@server.tool("delete_task")
async def delete_task_tool(context, params: DeleteTaskParams) -> TaskResult:
    """
    Remove a task from the list
    Example Input: {"user_id": "ziakhan", "task_id": 2}
    Example Output: {"task_id": 2, "status": "deleted", "title": "Old task"}
    """
    try:
        with Session(engine) as session:
            task = session.get(Task, params.task_id)
            
            if not task or task.user_id != params.user_id:
                raise McpError("Task not found or unauthorized")
                
            title = task.title
            session.delete(task)
            session.commit()
            
            return TaskResult(
                task_id=params.task_id,
                status="deleted",
                title=title
            )
    except Exception as e:
        raise McpError(f"Failed to delete task: {str(e)}")


@server.tool("update_task")
async def update_task_tool(context, params: UpdateTaskParams) -> TaskResult:
    """
    Modify task title or description
    Example Input: {"user_id": "ziakhan", "task_id": 1, "title": "Buy groceries and fruits"}
    Example Output: {"task_id": 1, "status": "updated", "title": "Buy groceries and fruits"}
    """
    try:
        with Session(engine) as session:
            task = session.get(Task, params.task_id)
            
            if not task or task.user_id != params.user_id:
                raise McpError("Task not found or unauthorized")
                
            if params.title is not None:
                task.title = params.title
            if params.description is not None:
                task.description = params.description
                
            session.add(task)
            session.commit()
            session.refresh(task)
            
            return TaskResult(
                task_id=task.id,
                status="updated",
                title=task.title
            )
    except Exception as e:
        raise McpError(f"Failed to update task: {str(e)}")


async def serve():
    """Start the MCP server."""
    async with server.serve():
        print("MCP Server running...")
        await asyncio.Future()  # Run forever


if __name__ == "__main__":
    asyncio.run(serve())
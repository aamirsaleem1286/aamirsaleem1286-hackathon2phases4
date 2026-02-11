from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from typing import Optional
from datetime import datetime
import os
from pydantic import BaseModel

from database.session import engine
from database.models import Conversation, Message, User
from services.agent_service import agent_service, ToolCallResult
from auth.deps import get_current_user

router = APIRouter()


class ChatRequest(BaseModel):
    conversation_id: Optional[int] = None
    message: str


class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: list[ToolCallResult]


@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest, current_user: User = Depends(get_current_user)):
    """
    Chat endpoint that receives user messages and returns AI responses.
    This is a stateless endpoint that retrieves conversation history from the database.
    """
    if not request.message:
        raise HTTPException(status_code=400, detail="Message is required")
    
    # Use the authenticated user's ID
    user_id = str(current_user.id)
    
    # Get or create conversation
    conversation = None
    if request.conversation_id:
        with Session(engine) as session:
            conversation = session.get(Conversation, request.conversation_id)
            if not conversation or conversation.user_id != user_id:
                raise HTTPException(status_code=404, detail="Conversation not found")
        conversation_id = request.conversation_id
    else:
        # Create new conversation
        with Session(engine) as session:
            conversation = Conversation(user_id=user_id)
            session.add(conversation)
            session.commit()
            session.refresh(conversation)
            conversation_id = conversation.id
    
    # Store user message in database
    with Session(engine) as session:
        user_msg = Message(
            user_id=user_id,
            conversation_id=conversation_id,
            role="user",
            content=request.message
        )
        session.add(user_msg)
        session.commit()
    
    # Retrieve conversation history for context
    with Session(engine) as session:
        messages = session.exec(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at)
        ).all()
        
        # Format messages for the AI agent
        conversation_history = []
        for msg in messages[:-1]:  # Exclude the current message
            conversation_history.append({
                "role": msg.role,
                "content": msg.content
            })
    
    # Process the message using the AI agent
    ai_response, tool_calls = agent_service.process_message(
        user_id=user_id,
        message=request.message,
        conversation_history=conversation_history
    )
    
    # Store AI response in database
    with Session(engine) as session:
        ai_msg = Message(
            user_id=user_id,
            conversation_id=conversation_id,
            role="assistant",
            content=ai_response
        )
        session.add(ai_msg)
        session.commit()
    
    return ChatResponse(
        conversation_id=conversation_id,
        response=ai_response,
        tool_calls=tool_calls
    )
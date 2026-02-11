from fastapi import APIRouter
from .auth import router as auth_router
from .tasks import router as tasks_router
from .chat import router as chat_router

api_router = APIRouter()
api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(tasks_router, prefix="/tasks", tags=["tasks"])
api_router.include_router(chat_router, prefix="/chat", tags=["chat"])
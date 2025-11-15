from fastapi import APIRouter
from pydantic import BaseModel
from api.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["chat"])
chat_service = ChatService(model="qwen2:7b")

class ChatInput(BaseModel):
    message: str

@router.post("/")
def chat(input: ChatInput):
    reply = chat_service.chat(input.message)
    return {"reply": reply}

@router.get("/history")
def get_history():
    return {"history": chat_service.get_history()}


from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Define the message format
class ChatRequest(BaseModel):
    message: str

# Create chat endpoint
@router.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message

    return {
        "user_message": user_message,
        "bot_response": f"You said: {user_message}"
    }

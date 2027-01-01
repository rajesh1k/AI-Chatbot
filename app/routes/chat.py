
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from uuid import uuid4

from app.services.chatbot import get_ai_response

from app.services.database import (
    create_conversation,
    get_conversation_history,
    save_message
)

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


@router.post("/chat")
def chat(request: ChatRequest):

    conversation_id = request.conversation_id or str(uuid4())

    try:
        if not request.conversation_id:
            create_conversation(conversation_id)

        history = get_conversation_history(conversation_id)

        answer, _ = get_ai_response(
            request.message,
            history
        )

        save_message(conversation_id, "user", request.message)
        save_message(conversation_id, "assistant", answer)

        return {
            "conversation_id": conversation_id,
            "user_message": request.message,
            "bot_response": answer
        }

    except Exception as e:
        print("CHATBOT ERROR:", repr(e))
        raise HTTPException(
            status_code=502,
            detail=str(e)
        )

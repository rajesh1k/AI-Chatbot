
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from uuid import uuid4
import json

from app.services.chatbot import get_ai_response_stream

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

        def generate():

            full_answer = ""

            try:
                for chunk in get_ai_response_stream(
                    request.message,
                    history
                ):
                    full_answer += chunk

                    yield json.dumps({
                        "type": "chunk",
                        "content": chunk
                    }) + "\n"

                save_message(
                    conversation_id,
                    "user",
                    request.message
                )

                save_message(
                    conversation_id,
                    "assistant",
                    full_answer
                )

                yield json.dumps({
                    "type": "done",
                    "conversation_id": conversation_id
                }) + "\n"

            except Exception as e:
                print("STREAM ERROR:", repr(e))

                yield json.dumps({
                    "type": "error",
                    "message": str(e)
                }) + "\n"

        return StreamingResponse(
            generate(),
            media_type="application/x-ndjson"
        )

    except Exception as e:
        print("CHATBOT ERROR:", repr(e))

        raise HTTPException(
            status_code=502,
            detail=str(e)
        )

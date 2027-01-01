
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def get_ai_response(message: str, history=None):

    conversation = ""

    if history:
        for item in history:
            role = item["role"]
            content = item["content"]

            conversation += f"{role}: {content}\n"

    prompt = f"""
You are a helpful AI assistant.
Remember the information shared earlier in this conversation.
Answer questions using the conversation history.

Previous conversation:
{conversation}

user: {message}
assistant:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    answer = response.json()["response"]

    return answer, None

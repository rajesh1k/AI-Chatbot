
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def get_ai_response_stream(message: str, history=None):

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
        "stream": True
    }

    with requests.post(
        OLLAMA_URL,
        json=payload,
        stream=True,
        timeout=(10, 300)
    ) as response:

        response.raise_for_status()

        for line in response.iter_lines():

            if line:
                data = json.loads(line)

                chunk = data.get("response", "")

                if chunk:
                    yield chunk


def get_ai_response(message: str, history=None):

    answer = "".join(
        get_ai_response_stream(message, history)
    )

    return answer, None

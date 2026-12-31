
from fastapi import FastAPI

app = FastAPI(title="AI Chatbot API")

@app.get("/")
def home():
    return {"message": "AI Chatbot Backend is running!"}

@app.post("/chat")
def chat(message: str):
    return {
        "user_message": message,
        "bot_response": f"You said: {message}"
    }

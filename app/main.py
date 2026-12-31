
from fastapi import FastAPI
from app.routes.chat import router as chat_router

app = FastAPI(
    title="AI Chatbot",
    description="My first AI chatbot backend",
    version="1.0.0"
)

app.include_router(chat_router)

@app.get("/")
def home():
    return {"message": "Welcome to AI Chatbot!"}

@app.get("/health")
def health_check():
    return {"status": "Running"}

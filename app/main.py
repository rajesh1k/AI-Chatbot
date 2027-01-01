

from fastapi import FastAPI
from app.routes.chat import router as chat_router
from app.services.database import init_db

app = FastAPI(title="AI Chatbot")

@app.on_event("startup")
def startup():
    init_db()

app.include_router(chat_router)

@app.get("/")
def home():
    return {"message": "Welcome to AI Chatbot!"}

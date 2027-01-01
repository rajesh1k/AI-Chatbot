
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes.chat import router as chat_router
from app.services.database import init_db

app = FastAPI(title="AI Chatbot")

@app.on_event("startup")
def startup():
    init_db()

# Connect chat API
app.include_router(chat_router)

# Serve frontend files
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

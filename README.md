# AI Chatbot – ChatGPT-Style Conversational Assistant

An AI-powered chatbot built using Python, FastAPI, Ollama, SQLite, HTML, CSS, and JavaScript. It generates responses in real time using streaming, providing a ChatGPT-like conversational experience.

## Application Screenshot

![AI Chatbot Screenshot](screenshots/chatbot-demo.png)

## Features

- Real-time streaming responses.
- Local LLM integration using Ollama.
- FastAPI-based REST API.
- Conversation history management.
- SQLite database integration.
- Unique conversation IDs.
- Interactive web-based frontend.
- Persistent conversation context.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | API development |
| Ollama | Local AI model execution |
| Qwen 2.5 3B | Language model |
| SQLite | Conversation storage |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |

## Project Structure

```text
AI-Chatbot/
│
├── app/
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   ├── routes/
│   │   └── chat.py
│   ├── services/
│   │   ├── chatbot.py
│   │   └── database.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama

Download Ollama from https://ollama.com/

Pull the required model:

```bash
ollama pull qwen2.5:3b
```

### 6. Start FastAPI

```bash
python -m uvicorn app.main:app --reload
```

### 7. Open the chatbot

Visit:

http://127.0.0.1:8000

## API Documentation

FastAPI automatically provides interactive API documentation:

http://127.0.0.1:8000/docs

## Future Improvements

- Markdown response rendering.
- User authentication.
- Multiple conversation management.
- Chat export functionality.
- Improved responsive UI.
- Deployment to a cloud platform.

## Author

Developed as a personal AI/ML and Python backend development project.

**Technologies:** Python | FastAPI | Ollama | SQLite | JavaScript
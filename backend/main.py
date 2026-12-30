from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Literal

from backend.llm import get_llm_response

# Initialize FastAPI
app = FastAPI(
    title="My AI Assistant",
    description="An AI chatbot powered by Groq",
    version="1.0.0"
)

# Define message structure
class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str

# Define request structure
class ChatRequest(BaseModel):
    messages: list[ChatMessage]

# Health check endpoint
@app.get("/api/health")
def health_check():
    return {
        "status": "running",
        "message": "AI Assistant backend is working"
    }

# Chat endpoint
@app.post("/api/chat")
def chat(request: ChatRequest):

    if not request.messages:
        raise HTTPException(
            status_code=400,
            detail="No messages provided"
        )

    try:
        messages = [
            message.model_dump()
            for message in request.messages
        ]

        answer = get_llm_response(messages)

        return {
            "answer": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"LLM request failed: {str(error)}"
        )

# Serve frontend
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

app.mount(
    "/",
    StaticFiles(directory=FRONTEND_DIR, html=True),
    name="frontend"
)
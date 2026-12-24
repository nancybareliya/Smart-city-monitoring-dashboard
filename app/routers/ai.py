
from typing import Literal
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.gemini_service import ask_gemini

router = APIRouter(prefix="/api/ai", tags=["AI Assistant"])


class ChatMessage(BaseModel):
    role: Literal["user", "model"]
    text: str


class QuestionRequest(BaseModel):
    question: str
    history: list[ChatMessage] = []


@router.post("/ask")
def ask_city_assistant(data: QuestionRequest):
    try:
        history = [
            {
                "role": message.role,
                "parts": [{"text": message.text}]
            }
            for message in data.history
        ]

        answer = ask_gemini(data.question, history)

        return {
            "question": data.question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"AI service temporarily unavailable: {str(e)}"
        )

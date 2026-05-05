from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx
import asyncio
import os

app = FastAPI()

# Разрешаем запросы с любых устройств (твой телефон сможет стучаться)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")

class ChatRequest(BaseModel):
    model: str = "gemma3:4b"
    messages: list
    stream: bool = False

@app.get("/")
def root():
    return {"message": "Welding AI Proxy is alive!"}

@app.post("/api/chat")
async def chat(request: ChatRequest):
    # Отправляем запрос в Ollama
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.post(
                f"{OLLAMA_URL}/api/chat",
                json=request.dict()
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}
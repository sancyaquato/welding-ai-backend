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

OLLAMA_URL = "http://localhost:11434" # Для локального прогона. На сервере это будет по-другому

class ChatRequest(BaseModel):
    model: str = "gemma3:4b"
    messages: list
    stream: bool = False

@app.post("/api/chat")
async def chat(request: ChatRequest):
    # Здесь будет отправка твоего запроса в Ollama (но на Render ты не сможешь запустить Ollama)
    return {"message": {"content": "Привет! Это прокси-сервер работает! Но реальная ИИ-модель пока не подключена."}}

# Эта строчка нужна для Render  
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=10000)
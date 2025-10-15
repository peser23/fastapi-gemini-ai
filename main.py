import os
from fastapi import FastAPI
from models import *
from ai.gemini import Gemini
from auth.throttling import apply_rate_limit

app = FastAPI()

@app.get("/"    )
async def root():
    return {"message":"API is running1"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    apply_rate_limit("global_unauthenticated_user")
    ai_platform = Gemini()
    response_text = ai_platform.chat(request.prompt)
    return ChatResponse(response=response_text)
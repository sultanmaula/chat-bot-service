from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse
from app.services.gemini_service import generate_chat
from app.utils.prompt_builder import build_prompt

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Chat Bot Service Running 🚀"}

@app.post("/generate-chat", response_model=ChatResponse)
async def generate_chat_endpoint(req: ChatRequest):
    prompt = build_prompt(req)
    chats = generate_chat(prompt)

    return {"chats": chats}
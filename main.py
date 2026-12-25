from fastapi import FastAPI
from pydantic import BaseModel
from app.llm import ask

app = FastAPI(title="FinTech RAG Assistant API")

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "FinTech RAG Assistant API is running"}

@app.post("/chat")
def chat(req: ChatRequest):
    answer, sources = ask(req.question)
    return {
        "question": req.question,
        "answer": answer,
        "sources": sources,
        "grounded": len(sources) > 0
    }
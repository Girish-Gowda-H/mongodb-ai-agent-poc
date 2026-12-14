
from fastapi import FastAPI
from pydantic import BaseModel

from agent import run_agent

app = FastAPI(title="MongoDB AI Agent")


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "MongoDB AI Agent API is running"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    result = run_agent(request.question)

    return result

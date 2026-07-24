from fastapi import FastAPI
from models import ChatRequest, ChatResponse
from chat_agent import ChatAgent


app = FastAPI(
    title="DURGASOFT AI Chat Agent",
    description="OpenAI powered AI Agent API",
    version="1.0"
)


agent = ChatAgent()


@app.get("/")
def home():
    return {
        "message": "AI Chat Agent is running"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    answer = agent.chat(
        request.message
    )

    return ChatResponse(
        response=answer
    )
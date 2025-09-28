from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from src.core.services.abs_scoping_service import AbsScopingService
from src.infrastructure.config.dependency_injection.dependency_injection import (
    get_scoping_service
)
from src.core.schemas.requests.chat_requests import ChatRequest

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/chat")
def chat(
    request: ChatRequest,
    scoping_service: AbsScopingService = Depends(get_scoping_service)
):
    latest_message = request.messages[-1].content[-1].text
    result = scoping_service.get_llm_response(latest_message)
    return {"text": result}

from fastapi import FastAPI
from fastapi.middleware.cors
import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    
    CORSMiddleware, 
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    
)

class ChatRequest(BaseModel):
    message: str

@app.post("/api/chat")
async def chat(request:
ChatRequest):
        
        return{"reply": "Hallo! Ich bin der Test-Assistent. Sie haben geschrieben: " + request.message}
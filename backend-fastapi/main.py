from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

from app.services.gemini_service import GeminiService
from app.services.sentiment_service import SentimentService
from app.services.soothing_service import SoothingService
from app.services.mongo_service import MongoService

load_dotenv()

app = FastAPI(title="EMBER API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
gemini_service = GeminiService(os.getenv("GEMINI_API_KEY"))
sentiment_service = SentimentService()
soothing_service = SoothingService(gemini_service)
mongo_service = MongoService()

class ChatRequest(BaseModel):
    message: str
    user_id: str
    context: Optional[List[dict]] = []

class SentimentRequest(BaseModel):
    text: str

class SoothingRequest(BaseModel):
    sentiment: str
    interests: List[str]

class ProfileRequest(BaseModel):
    user_id: str
    age: int
    location: str
    interests: List[str]
    emotional_baseline: int
    language: str

class MemoryRequest(BaseModel):
    user_id: str
    incident: str
    theme: str
    coping: str
    sentiment: str

@app.get("/")
async def root():
    return {"message": "EMBER API is running"}

@app.post("/chat")
async def chat(request: ChatRequest):
    print(f"Received chat request: {request.message}")
    try:
        response = await gemini_service.generate_response(
            request.message, 
            request.user_id, 
            request.context
        )
        return {"message": response}
    except Exception as e:
        print(f"Chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/sentiment")
async def analyze_sentiment(request: SentimentRequest):
    try:
        sentiment = sentiment_service.analyze(request.text)
        return {"sentiment": sentiment}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/soothing")
async def get_soothing_content(request: SoothingRequest):
    try:
        content = await soothing_service.generate_content(
            request.sentiment, 
            request.interests
        )
        return content
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/profile")
async def create_profile(request: ProfileRequest):
    try:
        profile = await mongo_service.create_profile(request.user_id, {
            "age": request.age,
            "location": request.location,
            "interests": request.interests,
            "emotional_baseline": request.emotional_baseline,
            "language": request.language
        })
        return {"success": True}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/profile/{user_id}")
async def get_profile(user_id: str):
    try:
        profile = await mongo_service.get_profile(user_id)
        if not profile:
            raise HTTPException(status_code=404, detail="Profile not found")
        profile["_id"] = str(profile["_id"])
        return profile
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/memory")
async def save_memory(request: MemoryRequest):
    try:
        # Analyze sentiment of the incident
        sentiment = sentiment_service.analyze(request.incident)
        
        memory = await mongo_service.save_memory(
            request.user_id, request.incident, request.theme, 
            request.coping, sentiment
        )
        return memory
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/memories/{user_id}")
async def get_memories(user_id: str):
    try:
        memories = await mongo_service.get_memories(user_id)
        return {"memories": memories}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
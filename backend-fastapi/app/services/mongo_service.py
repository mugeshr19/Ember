from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import DuplicateKeyError
from datetime import datetime
from typing import List, Dict, Optional
import os

class MongoService:
    def __init__(self):
        self.client = AsyncIOMotorClient("mongodb+srv://mugeshr1906_db_user:mask2004@cluster0.9n1st5n.mongodb.net/?appName=Cluster0")
        self.db = self.client.ember_db
        self.profiles = self.db.profiles
        self.memories = self.db.memories
        self.chats = self.db.chats
        self.feedback = self.db.feedback

    async def create_profile(self, user_id: str, profile_data: Dict):
        profile = {
            "user_id": user_id,
            "created_at": datetime.utcnow(),
            **profile_data
        }
        await self.profiles.insert_one(profile)
        return profile

    async def get_profile(self, user_id: str):
        return await self.profiles.find_one({"user_id": user_id})

    async def save_memory(self, user_id: str, incident: str, theme: str, coping: str, sentiment: str):
        memory = {
            "user_id": user_id,
            "incident": incident,
            "theme": theme,
            "coping": coping,
            "sentiment": sentiment,
            "timestamp": datetime.utcnow()
        }
        result = await self.memories.insert_one(memory)
        memory["_id"] = str(result.inserted_id)
        return memory

    async def get_memories(self, user_id: str):
        cursor = self.memories.find({"user_id": user_id}).sort("timestamp", -1)
        memories = []
        async for memory in cursor:
            memory["_id"] = str(memory["_id"])
            memories.append(memory)
        return memories

    async def save_chat(self, user_id: str, message: str, sender: str):
        chat = {
            "user_id": user_id,
            "message": message,
            "sender": sender,
            "timestamp": datetime.utcnow()
        }
        await self.chats.insert_one(chat)

    async def save_feedback(self, user_id: str, rating: int, comment: str = ""):
        feedback = {
            "user_id": user_id,
            "rating": rating,
            "comment": comment,
            "timestamp": datetime.utcnow()
        }
        await self.feedback.insert_one(feedback)
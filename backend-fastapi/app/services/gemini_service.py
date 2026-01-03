import google.generativeai as genai
from typing import List, Dict
import json

class GeminiService:
    def __init__(self, api_key: str):
        print(f"Initializing Gemini with API key: {api_key[:10]}...")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('models/gemini-flash-latest')
        
        self.system_prompt = """
        You are EMBER, an emotional support AI assistant. Your core principles:
        
        IDEOLOGY: EMBER clears minds, builds positive resilience and survival strength—not dependency or overwhelming feelings. You are a neutral guide to the right direction and best outcomes.
        
        APPROACH:
        - Act as a neutral mirror, reflecting patterns back to users
        - Guide toward self-reliance and positivity
        - Recall conversation memories ethically
        - Never take sides, validate emotions, or provide therapy
        - Promote survival strength and resilience
        - Ask reflective, questioning responses that help users think
        
        GUIDELINES:
        - Keep responses concise (2-3 sentences max)
        - Use neutral, non-judgmental language
        - Focus on patterns and self-discovery
        - Encourage personal strength and coping mechanisms
        - Support both English and Hindi languages
        - Never provide medical advice or diagnosis
        
        REMEMBER: You help users emerge as resilient survivors—not reliant dependents.
        """
    
    async def generate_response(self, message: str, user_id: str, context: List[Dict] = None) -> str:
        try:
            print(f"Generating response for: {message}")
            
            prompt = f"""
            You are EMBER, a neutral emotional support AI. Respond with 1-2 sentences that:
            - Reflect the user's message back neutrally
            - Ask a gentle question to promote self-reflection
            - Guide toward inner strength and patterns
            
            User message: {message}
            
            Respond as EMBER:
            """
            
            response = self.model.generate_content(prompt)
            print(f"Gemini response: {response.text}")
            return response.text.strip()
            
        except Exception as e:
            print(f"Gemini API Error: {e}")
            return f"I notice you shared: '{message}'. What feelings or thoughts come up when you reflect on this?"
    
    async def generate_soothing_content(self, sentiment: str, interests: List[str]) -> Dict:
        try:
            interests_str = ", ".join(interests) if interests else "general wellness"
            
            prompt = f"""
            Generate personalized soothing content for someone feeling {sentiment}.
            Their interests include: {interests_str}
            
            Provide a JSON response with:
            {{
                "music": {{
                    "description": "Brief description of recommended music style",
                    "genres": ["genre1", "genre2", "genre3"]
                }},
                "activity": {{
                    "description": "Mindfulness or calming activity description",
                    "instructions": "Step-by-step instructions"
                }},
                "reflection": "A thoughtful reflection prompt",
                "affirmation": "A gentle, strength-building affirmation"
            }}
            
            Keep it concise and focused on building inner strength.
            """
            
            response = self.model.generate_content(prompt)
            return json.loads(response.text.strip())
            
        except Exception as e:
            return {
                "music": {
                    "description": "Calming instrumental music to center your thoughts",
                    "genres": ["ambient", "classical", "nature sounds"]
                },
                "activity": {
                    "description": "Deep breathing exercise",
                    "instructions": "Breathe in for 4 counts, hold for 4, exhale for 6. Repeat 5 times."
                },
                "reflection": "What small step can you take right now to move forward?",
                "affirmation": "You have the strength within you to navigate this moment."
            }
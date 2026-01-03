from typing import List, Dict
from .gemini_service import GeminiService

class SoothingService:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service
        
        # Fallback content for different sentiments
        self.fallback_content = {
            'negative': {
                'music': {
                    'description': 'Gentle, calming music to ease tension',
                    'genres': ['ambient', 'classical', 'soft instrumental']
                },
                'activity': {
                    'description': 'Grounding exercise using your senses',
                    'instructions': 'Name 5 things you can see, 4 you can touch, 3 you can hear, 2 you can smell, 1 you can taste.'
                },
                'reflection': 'What is one small thing that went well today, even if it seems insignificant?',
                'affirmation': 'This difficult moment is temporary. You have survived challenges before.'
            },
            'neutral': {
                'music': {
                    'description': 'Balanced, peaceful music for clarity',
                    'genres': ['nature sounds', 'meditation music', 'soft piano']
                },
                'activity': {
                    'description': 'Mindful breathing with visualization',
                    'instructions': 'Breathe slowly while imagining a peaceful place. Focus on the details of this safe space.'
                },
                'reflection': 'What would you like to focus your energy on right now?',
                'affirmation': 'You are exactly where you need to be in this moment.'
            },
            'positive': {
                'music': {
                    'description': 'Uplifting music to maintain your positive energy',
                    'genres': ['upbeat instrumental', 'world music', 'acoustic']
                },
                'activity': {
                    'description': 'Gratitude reflection practice',
                    'instructions': 'Write down three things you appreciate about yourself and three about your current situation.'
                },
                'reflection': 'How can you use this positive energy to support your goals?',
                'affirmation': 'Your positive energy is a strength that can guide you forward.'
            }
        }
    
    async def generate_content(self, sentiment: str, interests: List[str]) -> Dict:
        try:
            # Try to get personalized content from Gemini
            content = await self.gemini.generate_soothing_content(sentiment, interests)
            return content
        except Exception:
            # Fallback to predefined content
            return self.fallback_content.get(sentiment, self.fallback_content['neutral'])
    
    def get_interest_based_suggestions(self, interests: List[str], sentiment: str) -> Dict:
        """Generate activity suggestions based on user interests"""
        suggestions = {
            'music': [],
            'activities': [],
            'hobbies': []
        }
        
        interest_mapping = {
            'music': {
                'activities': ['Listen to your favorite calming playlist', 'Try humming or singing softly'],
                'music_genres': ['based on your music taste', 'acoustic versions of favorites']
            },
            'reading': {
                'activities': ['Read a few pages of poetry', 'Browse inspiring quotes'],
                'music_genres': ['ambient reading music', 'soft classical']
            },
            'sports': {
                'activities': ['Do gentle stretching', 'Take a short walk'],
                'music_genres': ['motivational instrumentals', 'rhythmic ambient']
            },
            'art': {
                'activities': ['Sketch or doodle freely', 'Look at beautiful artwork online'],
                'music_genres': ['creative ambient', 'artistic instrumentals']
            }
        }
        
        for interest in interests:
            if interest.lower() in interest_mapping:
                mapping = interest_mapping[interest.lower()]
                suggestions['activities'].extend(mapping.get('activities', []))
                suggestions['music'].extend(mapping.get('music_genres', []))
        
        return suggestions
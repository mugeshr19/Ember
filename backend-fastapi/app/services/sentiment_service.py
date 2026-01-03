from textblob import TextBlob
from langdetect import detect
import re

class SentimentService:
    def __init__(self):
        # Hindi sentiment keywords (basic implementation)
        self.hindi_positive = ['खुश', 'अच्छा', 'बेहतर', 'प्रसन्न', 'संतुष्ट', 'उत्साहित']
        self.hindi_negative = ['दुखी', 'परेशान', 'चिंतित', 'गुस्सा', 'निराश', 'डरा']
    
    def analyze(self, text: str) -> str:
        try:
            # Detect language
            lang = detect(text)
            
            if lang == 'hi':  # Hindi
                return self._analyze_hindi(text)
            else:  # English and others
                return self._analyze_english(text)
                
        except Exception:
            # Fallback to English analysis
            return self._analyze_english(text)
    
    def _analyze_english(self, text: str) -> str:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        # Check for explicit emotional words
        text_lower = text.lower()
        negative_words = ['sad', 'depressed', 'down', 'upset', 'crying', 'hurt', 'pain', 'angry', 'frustrated', 'anxious', 'worried', 'scared', 'afraid', 'lonely', 'tired', 'exhausted', 'stressed', 'overwhelmed', 'hopeless', 'disappointed', 'confused', 'lost', 'broken', 'empty', 'numb']
        positive_words = ['happy', 'joy', 'excited', 'great', 'amazing', 'wonderful', 'good', 'better', 'fantastic', 'awesome', 'love', 'grateful', 'thankful', 'proud', 'confident', 'hopeful', 'peaceful', 'calm', 'relaxed', 'energetic', 'motivated', 'inspired', 'blessed', 'content']
        
        if any(word in text_lower for word in negative_words):
            return 'negative'
        elif any(word in text_lower for word in positive_words):
            return 'positive'
        elif polarity > 0.1:
            return 'positive'
        elif polarity < -0.1:
            return 'negative'
        else:
            return 'neutral'
    
    def _analyze_hindi(self, text: str) -> str:
        text_lower = text.lower()
        
        positive_count = sum(1 for word in self.hindi_positive if word in text_lower)
        negative_count = sum(1 for word in self.hindi_negative if word in text_lower)
        
        if positive_count > negative_count:
            return 'positive'
        elif negative_count > positive_count:
            return 'negative'
        else:
            return 'neutral'
    
    def get_emotion_score(self, text: str) -> float:
        """Returns emotion intensity score from 1-10"""
        try:
            blob = TextBlob(text)
            # Convert polarity (-1 to 1) to emotion score (1 to 10)
            # Negative emotions get lower scores, positive get higher
            base_score = 5  # neutral baseline
            polarity_influence = blob.sentiment.polarity * 3
            subjectivity_influence = blob.sentiment.subjectivity * 2
            
            score = base_score + polarity_influence + subjectivity_influence
            return max(1, min(10, score))
            
        except Exception:
            return 5.0  # neutral fallback
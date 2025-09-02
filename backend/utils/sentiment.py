import requests
import json
from flask import current_app

class SentimentAnalyzer:
    """Hugging Face sentiment analysis integration"""
    
    def __init__(self):
        self.api_url = None
        self.headers = None
    
    def _initialize(self):
        """Initialize API configuration"""
        if not self.api_url:
            self.api_url = current_app.config['HUGGINGFACE_API_URL']
            api_key = current_app.config['HUGGINGFACE_API_KEY']
            self.headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
    
    def analyze_sentiment(self, text):
        """
        Analyze sentiment of text using Hugging Face API
        
        Returns:
            dict: {
                'sentiment': 'POSITIVE'|'NEGATIVE'|'NEUTRAL',
                'score': float,
                'confidence': float,
                'friendly_message': str
            }
        """
        self._initialize()
        
        try:
            # Prepare the request
            payload = {
                "inputs": text,
                "options": {
                    "wait_for_model": True,
                    "use_cache": False
                }
            }
            
            # Make API request
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return self._process_sentiment_result(result)
            else:
                # Fallback for demo purposes
                return self._get_demo_sentiment(text)
                
        except Exception as e:
            current_app.logger.error(f"Sentiment analysis error: {str(e)}")
            return self._get_demo_sentiment(text)
    
    def _process_sentiment_result(self, api_result):
        """Process Hugging Face API result for siebert/sentiment-roberta-large-english model"""
        try:
            # The API returns a list of predictions
            if isinstance(api_result, list) and len(api_result) > 0:
                predictions = api_result[0]
                
                # Find the highest confidence prediction
                best_prediction = max(predictions, key=lambda x: x['score'])
                
                sentiment_label = best_prediction['label']
                confidence = best_prediction['score']
                
                # The siebert model returns POSITIVE/NEGATIVE labels directly
                sentiment_map = {
                    'POSITIVE': 'POSITIVE',
                    'NEGATIVE': 'NEGATIVE'
                }
                
                sentiment = sentiment_map.get(sentiment_label, 'NEUTRAL')
                
                # Calculate sentiment score (-1 to 1)
                if sentiment == 'POSITIVE':
                    score = confidence
                elif sentiment == 'NEGATIVE':
                    score = -confidence
                else:
                    # For neutral (shouldn't happen with siebert model, but safety fallback)
                    score = 0.0
                
                # If confidence is low (< 0.6), treat as neutral
                if confidence < 0.6:
                    sentiment = 'NEUTRAL'
                    score = 0.0
                
                return {
                    'sentiment': sentiment,
                    'score': round(score, 2),
                    'confidence': round(confidence, 2),
                    'friendly_message': self._get_friendly_message(sentiment, confidence)
                }
            
        except Exception as e:
            current_app.logger.error(f"Error processing sentiment result: {str(e)}")
        
        return self._get_demo_sentiment("")
    
    def _get_demo_sentiment(self, text):
        """Generate demo sentiment for development/fallback"""
        # Simple keyword-based sentiment for demo
        positive_words = ['happy', 'great', 'amazing', 'wonderful', 'excited', 'grateful', 'love', 'perfect', 'awesome', 'fantastic']
        negative_words = ['sad', 'terrible', 'awful', 'hate', 'angry', 'frustrated', 'disappointed', 'worried', 'stressed', 'difficult']
        
        text_lower = text.lower()
        
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            sentiment = 'POSITIVE'
            score = 0.8
            confidence = 0.85
        elif negative_count > positive_count:
            sentiment = 'NEGATIVE'
            score = -0.7
            confidence = 0.82
        else:
            sentiment = 'NEUTRAL'
            score = 0.1
            confidence = 0.65
        
        return {
            'sentiment': sentiment,
            'score': score,
            'confidence': confidence,
            'friendly_message': self._get_friendly_message(sentiment, confidence)
        }
    
    def _get_friendly_message(self, sentiment, confidence):
        """Generate friendly, encouraging messages based on sentiment"""
        
        if sentiment == 'POSITIVE':
            messages = [
                "Great vibes today! 🌞 Keep shining!",
                "Your positivity is contagious! ✨",
                "What a wonderful day you're having! 🌸",
                "Love this energy! You're doing amazing! 💫",
                "Your happiness brightens the world! 🌈"
            ]
        elif sentiment == 'NEGATIVE':
            messages = [
                "It's okay to feel low sometimes 💙 Tomorrow is a new day.",
                "Sending you virtual hugs 🤗 You're stronger than you know.",
                "Every storm passes. You've got this! 🌦️➡️☀️",
                "Take some deep breaths. You're not alone in this journey 🌿",
                "Be gentle with yourself today. Healing takes time 💚"
            ]
        else:  # NEUTRAL
            messages = [
                "Calm and steady - a balanced day 🌿",
                "Sometimes neutral is perfect. Finding your center 🧘‍♀️",
                "Peaceful vibes today. Embracing the quiet moments ☁️",
                "A gentle day calls for gentle thoughts 🕊️",
                "In the middle ground, we find our peace 🌅"
            ]
        
        # Select message based on confidence (for variety)
        index = int(confidence * len(messages)) % len(messages)
        return messages[index]

# Global instance
sentiment_analyzer = SentimentAnalyzer()

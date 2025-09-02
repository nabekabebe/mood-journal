import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration class"""
    
    # Flask Configuration
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database Configuration
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///mood_journal.db'
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Hugging Face API Configuration
    HUGGINGFACE_API_KEY = os.environ.get('HUGGINGFACE_API_KEY')
    HUGGINGFACE_API_URL = 'https://api-inference.huggingface.co/models/siebert/sentiment-roberta-large-english'
    
    # IntaSend Payment Configuration
    INTASEND_PUBLISHABLE_KEY = os.environ.get('INTASEND_PUBLISHABLE_KEY') or 'demo-publishable-key'
    INTASEND_SECRET_KEY = os.environ.get('INTASEND_SECRET_KEY') or 'demo-secret-key'
    INTASEND_TEST_MODE = os.environ.get('INTASEND_TEST_MODE', 'true').lower() == 'true'
    
    # Application Settings
    JOURNAL_FREE_DAYS_LIMIT = 7
    PRO_PLAN_PRICE = 500  # KES (Kenyan Shillings)
    
    # CORS Settings
    CORS_ORIGINS = ["http://localhost:3000", "http://127.0.0.1:3000", "*"]

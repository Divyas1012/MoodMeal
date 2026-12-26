import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'moodmeal-ai-luxury-secret-key-2024'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///database/moodmeal.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # API Keys
    SPOONACULAR_API_KEY = os.environ.get('SPOONACULAR_API_KEY') or 'demo-key'
    GOOGLE_MAPS_API_KEY = os.environ.get('GOOGLE_MAPS_API_KEY') or 'demo-key'
    
    # Mood detection settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

    DEBUG = True
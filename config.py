import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY')
    if not SECRET_KEY:
        raise ValueError("No FLASK_SECRET_KEY set for Flask application. Check your .env file.")
        
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///branchedit_v2.db')
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = 'storage'
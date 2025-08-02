import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    FIREBASE_CREDENTIALS = 'firebase-creds.json'

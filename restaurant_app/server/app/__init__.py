from flask import Flask
from flask_cors import CORS
import firebase_admin
from firebase_admin import credentials, firestore, storage

def create_app():
    app = Flask(__name__)
    CORS(app)
    
    # Initialize Firebase
    cred = credentials.Certificate("firebase-creds.json")
    firebase_admin.initialize_app(cred, {
        'storageBucket': 'your-bucket-name.appspot.com'
    })
    
    db = firestore.client()
    bucket = storage.bucket()
    
    app.config['db'] = db
    app.config['bucket'] = bucket
    
    from app.routes import main
    app.register_blueprint(main)
    
    return app

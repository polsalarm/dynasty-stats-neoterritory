from flask import Flask
from app.routes import main
import os

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'independence-data-modeling-secret-key'
    app.config['DATABASE'] = os.path.join(os.path.dirname(__file__), 'data', 'independence_model.db')
    
    # Register blueprints
    app.register_blueprint(main.bp)
    
    return app
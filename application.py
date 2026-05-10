# ============================================================
# app.py - Main Flask Application Entry Point
# Cloud-Based Bus Pass System
# ============================================================

from flask import Flask
from flask_login import LoginManager
from dotenv import load_dotenv
from pymongo import MongoClient
import os

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# ── Secret key for session management ──────────────────────
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'fallback-secret-key-change-in-production')

# ── MongoDB Atlas Connection ────────────────────────────────
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/bus_pass_db')
client = MongoClient(MONGO_URI)
db = client.get_database('bus_pass_db')

# Make db accessible to blueprints via app config
app.config['DB'] = db

# ── Flask-Login Setup ───────────────────────────────────────
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'          # redirect here if not logged in
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'warning'

# ── User Loader (required by Flask-Login) ──────────────────
from models.user import load_user_by_id
@login_manager.user_loader
def load_user(user_id):
    return load_user_by_id(user_id, db)

# ── Register Blueprints ─────────────────────────────────────
from routes.auth_routes import auth_bp
from routes.ticket_routes import ticket_bp
from routes.admin_routes import admin_bp
from routes.main_routes import main_bp

app.register_blueprint(auth_bp,   url_prefix='/auth')
app.register_blueprint(ticket_bp, url_prefix='/tickets')
app.register_blueprint(admin_bp,  url_prefix='/admin')
app.register_blueprint(main_bp)   # no prefix → handles '/'

# ── Run ─────────────────────────────────────────────────────
# AWS Elastic Beanstalk looks for 'application' variable
application = app

if __name__ == '__main__':
    application.run(debug=False)

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    # Load config
    from config import Config
    app.config.from_object(Config)
    db.init_app(app)
    login_manager.init_app(app)

    from . import models
    with app.app_context():
        db.create_all()

    return app


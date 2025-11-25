from .routes import login_route, admin_routes, doctor_routes, patient_routes, home_routes
from flask import Flask, session
from flask_sqlalchemy import SQLAlchemy
import os
from .models import Admin, Doctor, Patient
from .extensions import db, login_manager
from werkzeug.security import generate_password_hash
from flask_migrate import Migrate

def create_app():
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    templates_dir = os.path.join(project_root, 'frontend', 'templates')
    static_dir = os.path.join(project_root, 'frontend', 'static')
    app = Flask(__name__, template_folder=templates_dir, static_folder=static_dir)
    # Loading config
    from config import Config
    app.config.from_object(Config)
    db.init_app(app)
    migrate = Migrate(app, db)
    login_manager.init_app(app)

    login_manager.login_view = 'login.login' 
    login_manager.login_message_category = 'info'

    from . import models
    @login_manager.user_loader
    def load_user(user_id):
        print(f"👤 load_user called for {user_id}")
        if not user_id:
            return None
        role, id_str = user_id.split("-", 1)
        user_id = int(id_str)

        if role == "admin":
            return Admin.query.get(user_id)
        elif role == "doctor":
            return Doctor.query.get(user_id)
        elif role == "patient":
            return Patient.query.get(user_id)
        return None



    with app.app_context():
        # db.create_all() # Uncomment if you want to create tables without migrations i.e. for the first time
        # Defining Admin Credentials
        if hasattr(Admin, "email"):
            if not Admin.query.filter_by(email='admin_hp@email.com').first():
                admin_user = Admin(email='admin_hp@email.com', password=generate_password_hash('admin123'), role='admin')
                db.session.add(admin_user)
                db.session.commit()

    from .routes import admin_routes, home_routes, login_route, doctor_routes, patient_routes
    app.register_blueprint(admin_routes.admin_bp)
    app.register_blueprint(home_routes.home_bp)
    app.register_blueprint(login_route.login_bp)
    app.register_blueprint(doctor_routes.doctor_bp)
    app.register_blueprint(patient_routes.patient_bp)


    return app


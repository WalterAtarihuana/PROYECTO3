import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from dotenv import load_dotenv

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()
limiter = Limiter(key_func=get_remote_address, default_limits=["200 per day", "50 per hour"])

def create_app():
    load_dotenv()
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.getenv("SECRET_KEY", "dev-key"),
        SQLALCHEMY_DATABASE_URI=os.getenv("SQLALCHEMY_DATABASE_URI", "sqlite:///portal.db"),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)
    login_manager.login_view = "auth.login"

    from .models import User, Subject, Enrollment
    with app.app_context():
        db.create_all()
        # Seed admin and one student if not present
        if not User.query.filter_by(email="admin@academia.com").first():
            User.create_user(
                fullname="Administrador",
                email="admin@academia.com",
                password="Passw0rd!",
                role="admin",
            )
        if not User.query.filter_by(email="walter@academia.com").first():
            User.create_user(
                fullname="Walter Estudiante",
                email="walter@academia.com",
                password="Walter123!",
                role="student",
            )
        # Seed a few subjects if empty
        if Subject.query.count() == 0:
            Subject.create("Matemáticas I")
            Subject.create("Programación I")
            Subject.create("Comunicación")

    from .blueprints.auth import auth_bp
    from .blueprints.dashboard import dashboard_bp
    from .blueprints.admin import admin_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")

    @app.route("/healthz")
    def healthz():
        return {"status": "ok"}

    return app

from flask import Flask
from pathlib import Path
from app.models import initialize_database


BASE_DIR = Path(__file__).resolve().parent.parent


def create_app():
    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "templates"),
        static_folder=str(BASE_DIR / "static")
    )

    app.config["SECRET_KEY"] = "testforge-development-key"

    initialize_database()

    from app.routes import main
    from app.api import api

    app.register_blueprint(main)
    app.register_blueprint(api)

    return app

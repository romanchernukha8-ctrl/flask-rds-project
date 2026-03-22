from flask import Flask
from dotenv import load_dotenv
import os
import logging


def create_app():
    # Load environment variables from .env file
    load_dotenv()

    app = Flask(__name__)

    # Configure logging (INFO level is enough for most cases)
    logging.basicConfig(level=logging.INFO)

    # App configuration
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "dev-secret")

    # Register routes (blueprints)
    from app.routes import bp
    app.register_blueprint(bp)

    return app

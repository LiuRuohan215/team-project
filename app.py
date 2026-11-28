"""Flask application factory and static frontend serving.

Authored by: 关童心 (backend API / task flow owner)
Module: M01 - application setup
"""

import os

from flask import Flask, jsonify, send_from_directory

from .database import init_db
from .models import db
from .routes_collab import collab_bp
from .routes_tasks import tasks_bp

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend")


def create_app(config_override=None):
    """Create and configure the Flask application."""
    app = Flask(__name__)

    # Default configuration: SQLite file stored in the instance folder.
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(
        base_dir, "taskmanager.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JSON_SORT_KEYS"] = False

    if config_override:
        app.config.update(config_override)

    # Register blueprints.
    app.register_blueprint(tasks_bp)
    app.register_blueprint(collab_bp)

    @app.after_request
    def add_cors_headers(response):
        """Allow the frontend page (file:// or localhost) to call the API."""
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        return response

    @app.route("/")
    def index():
        return send_from_directory(FRONTEND_DIR, "index.html")

    @app.route("/app.js")
    def app_js():
        return send_from_directory(FRONTEND_DIR, "app.js")

    @app.route("/api/health")
    def health():
        return jsonify({"status": "ok", "service": "task-manager"})

    # Initialise the database (create tables + seed data).
    init_db(app)

    return app

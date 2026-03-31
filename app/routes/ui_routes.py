from flask import Blueprint, send_from_directory
import os

ui_bp = Blueprint("ui", __name__)

@ui_bp.route("/")
def index():
    static_dir = os.path.join(os.path.dirname(__file__), "..", "static")
    return send_from_directory(static_dir, "index.html")

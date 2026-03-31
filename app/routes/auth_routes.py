from flask import Blueprint, request, jsonify
from app.services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__)
_service = AuthService()


@auth_bp.route("/register", methods=["POST"])
def register():
    body = request.get_json(silent=True) or {}
    username = body.get("username", "").strip()
    password = body.get("password", "")
    try:
        AuthService().register(username, password)
        return jsonify({"message": "User registered successfully."}), 201
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@auth_bp.route("/login", methods=["POST"])
def login():
    body = request.get_json(silent=True) or {}
    username = body.get("username", "").strip()
    password = body.get("password", "")
    try:
        token = AuthService().login(username, password)
        return jsonify({"token": token}), 200
    except (PermissionError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 401

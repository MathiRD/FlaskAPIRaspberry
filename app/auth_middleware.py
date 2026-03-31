from functools import wraps
from flask import request, jsonify
from app.services.auth_service import AuthService


def require_auth(f):
    """Decorator that validates a Bearer JWT on every protected route."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid Authorization header."}), 401
        token = auth_header[len("Bearer "):]
        payload = AuthService.decode_token(token)
        if payload is None:
            return jsonify({"error": "Token is invalid or expired."}), 401
        return f(*args, **kwargs)
    return wrapper

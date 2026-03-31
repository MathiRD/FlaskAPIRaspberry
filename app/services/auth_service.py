import hashlib
import hmac
import os
import time
import base64
import json
from flask import current_app
from app.repositories.user_repository import UserRepository


def _hash_password(password: str) -> str:
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 260_000)
    return base64.b64encode(salt + dk).decode()


def _verify_password(password: str, stored_hash: str) -> bool:
    raw = base64.b64decode(stored_hash.encode())
    salt, dk = raw[:16], raw[16:]
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 260_000)
    return hmac.compare_digest(dk, candidate)


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _sign(payload: dict, secret: str) -> str:
    header = _b64url(json.dumps({"alg": "HS256", "typ": "JWT"}).encode())
    body = _b64url(json.dumps(payload).encode())
    sig = hmac.new(
        secret.encode(),
        f"{header}.{body}".encode(),
        hashlib.sha256,
    ).digest()
    return f"{header}.{body}.{_b64url(sig)}"


def _verify_token(token: str, secret: str) -> dict | None:
    try:
        header, body, sig = token.split(".")
        expected = hmac.new(
            secret.encode(),
            f"{header}.{body}".encode(),
            hashlib.sha256,
        ).digest()
        if not hmac.compare_digest(_b64url(expected).encode(), sig.encode()):
            return None
        payload = json.loads(base64.urlsafe_b64decode(body + "=="))
        if payload.get("exp", 0) < time.time():
            return None
        return payload
    except Exception:
        return None


class AuthService:
    def __init__(self):
        self.repo = UserRepository()

    def register(self, username: str, password: str):
        if not username or not password:
            raise ValueError("Username and password are required.")
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters.")
        if self.repo.find_by_username(username):
            raise ValueError("Username already taken.")
        password_hash = _hash_password(password)
        self.repo.create(username, password_hash)

    def login(self, username: str, password: str) -> str:
        user = self.repo.find_by_username(username)
        if not user or not _verify_password(password, user["password_hash"]):
            raise PermissionError("Invalid credentials.")
        secret = current_app.config["SECRET_KEY"]
        expiry = current_app.config["JWT_EXPIRATION_DELTA"]
        payload = {
            "sub": user["id"],
            "username": user["username"],
            "exp": time.time() + expiry.total_seconds(),
        }
        return _sign(payload, secret)

    @staticmethod
    def decode_token(token: str) -> dict | None:
        return _verify_token(token, current_app.config["SECRET_KEY"])

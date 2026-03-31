import os
from datetime import timedelta


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")
    DATABASE_PATH = os.environ.get("DATABASE_PATH", "data.db")
    JWT_EXPIRATION_DELTA = timedelta(hours=1)
    DEBUG = os.environ.get("FLASK_DEBUG", "false").lower() == "true"

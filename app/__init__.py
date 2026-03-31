from flask import Flask
from .routes.data_routes import data_bp
from .routes.auth_routes import auth_bp
from .routes.ui_routes import ui_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    with app.app_context():
        from .database import init_db
        init_db()

    app.register_blueprint(ui_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(data_bp, url_prefix="/data")

    return app

import sqlite3
from flask import current_app, g


def get_db():
    """Return a per-request database connection, creating it if needed."""
    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE_PATH"],
            detect_types=sqlite3.PARSE_DECLTYPES,
        )
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(error=None):
    """Close the database connection at the end of the request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create tables and register teardown on the current app."""
    app = current_app._get_current_object()
    app.teardown_appcontext(close_db)

    db = get_db()
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL
        );

        CREATE TABLE IF NOT EXISTS data (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            value TEXT    NOT NULL
        );
        """
    )
    db.commit()

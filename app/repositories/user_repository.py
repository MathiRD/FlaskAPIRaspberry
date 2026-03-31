from app.database import get_db


class UserRepository:
    """All SQL for the *users* table lives here."""

    def find_by_username(self, username: str):
        db = get_db()
        row = db.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        if row is None:
            return None
        return {"id": row["id"], "username": row["username"], "password_hash": row["password_hash"]}

    def create(self, username: str, password_hash: str) -> int:
        db = get_db()
        cursor = db.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash),
        )
        db.commit()
        return cursor.lastrowid

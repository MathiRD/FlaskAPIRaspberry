from app.database import get_db


class DataRepository:
    """All SQL for the *data* table lives here."""

    def get_all(self):
        db = get_db()
        rows = db.execute("SELECT id, value FROM data").fetchall()
        return [{"id": row["id"], "data": row["value"]} for row in rows]

    def create(self, value: str) -> int:
        db = get_db()
        cursor = db.execute("INSERT INTO data (value) VALUES (?)", (value,))
        db.commit()
        return cursor.lastrowid

    def get_by_id(self, record_id: int):
        db = get_db()
        row = db.execute(
            "SELECT id, value FROM data WHERE id = ?", (record_id,)
        ).fetchone()
        if row is None:
            return None
        return {"id": row["id"], "data": row["value"]}

    def delete(self, record_id: int) -> bool:
        db = get_db()
        cursor = db.execute("DELETE FROM data WHERE id = ?", (record_id,))
        db.commit()
        return cursor.rowcount > 0

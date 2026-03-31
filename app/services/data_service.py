from app.repositories.data_repository import DataRepository


class DataService:
    """Business rules for data records."""

    def __init__(self):
        self.repo = DataRepository()

    def list_all(self):
        return self.repo.get_all()

    def add(self, value: str):
        if not value or not value.strip():
            raise ValueError("Value must not be empty.")
        if len(value) > 500:
            raise ValueError("Value must be 500 characters or fewer.")
        record_id = self.repo.create(value.strip())
        return self.repo.get_by_id(record_id)

    def remove(self, record_id: int):
        deleted = self.repo.delete(record_id)
        if not deleted:
            raise LookupError(f"Record {record_id} not found.")

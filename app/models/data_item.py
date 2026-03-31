from dataclasses import dataclass


@dataclass
class DataItem:
    id: int
    value: str

    def to_dict(self) -> dict:
        return {"id": self.id, "data": self.value}

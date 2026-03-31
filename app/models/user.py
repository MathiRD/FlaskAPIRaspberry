from dataclasses import dataclass


@dataclass
class User:
    id: int
    username: str
    password: str  # hash bcrypt armazenado

    def to_dict(self) -> dict:
        return {"id": self.id, "username": self.username}

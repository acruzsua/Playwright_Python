from __future__ import annotations

from framework.models.user import User


class UserBuilder:
    def __init__(self, username: str = "", password: str = "") -> None:
        self.username = username
        self.password = password

    @classmethod
    def standard_user(cls) -> "UserBuilder":
        return cls(username="standard_user", password="secret_sauce")

    @classmethod
    def invalid_user(cls) -> "UserBuilder":
        return cls(username="invalid", password="secret_sauce")

    def build(self) -> User:
        return User(username=self.username, password=self.password)

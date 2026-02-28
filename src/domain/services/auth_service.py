import bcrypt
from src.domain.entities.user import User
from src.ports.input.auth_port import AuthPort
from src.ports.output.user_repository_port import UserRepositoryPort


class AuthService(AuthPort):
    def __init__(self, user_repo: UserRepositoryPort):
        self._repo = user_repo

    def authenticate(self, username: str, password: str) -> User | None:
        record = self._repo.get_by_username(username)
        if record is None:
            return None

        hashed = record.get("hashed_password", "")
        password_matches = bcrypt.checkpw(
            password.encode("utf-8"),
            hashed if isinstance(hashed, bytes) else hashed.encode("utf-8"),
        )
        if not password_matches:
            return None

        return User(username=record["username"], rol=record["rol"])

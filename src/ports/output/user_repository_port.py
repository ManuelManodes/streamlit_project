from abc import ABC, abstractmethod


class UserRepositoryPort(ABC):
    @abstractmethod
    def get_by_username(self, username: str) -> dict | None:
        """Retorna el documento del usuario (username, hashed_password, rol) o None."""
        ...

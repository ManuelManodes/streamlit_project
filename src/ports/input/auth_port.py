from abc import ABC, abstractmethod
from src.domain.entities.user import User


class AuthPort(ABC):
    @abstractmethod
    def authenticate(self, username: str, password: str) -> User | None:
        """Verifica credenciales y retorna el User si son válidas, o None."""
        ...

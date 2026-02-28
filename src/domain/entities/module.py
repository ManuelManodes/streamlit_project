from dataclasses import dataclass, field


@dataclass
class Module:
    name: str
    allowed_roles: list[str] = field(default_factory=list)

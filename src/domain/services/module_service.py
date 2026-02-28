from src.domain.entities.module import Module

# Definición centralizada de módulos y sus roles permitidos
ALL_MODULES: list[Module] = [
    Module(name="🏠 Inicio",           allowed_roles=["admin", "editor", "viewer"]),
    Module(name="📂 Carga de Archivos", allowed_roles=["admin", "editor"]),
    Module(name="👥 Usuarios",         allowed_roles=["admin"]),
    Module(name="⚙️ Configuración",   allowed_roles=["admin"]),
]


class ModuleService:
    def get_modules_for_role(self, rol: str) -> list[Module]:
        return [m for m in ALL_MODULES if rol in m.allowed_roles]

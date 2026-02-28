# Composición raíz: instancia dependencias y lanza la UI
from src.adapters.secondary.mongo_user_repo import MongoUserRepo
from src.domain.services.auth_service import AuthService
from src.domain.services.module_service import ModuleService
from src.adapters.primary.streamlit_ui import main_ui

# Inyección de dependencias
_user_repo = MongoUserRepo()
_auth_service = AuthService(user_repo=_user_repo)
_module_service = ModuleService()

main_ui.run(auth_service=_auth_service, module_service=_module_service)

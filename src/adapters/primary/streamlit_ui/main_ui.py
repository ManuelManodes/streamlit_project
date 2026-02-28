import streamlit as st
from src.ports.input.auth_port import AuthPort
from src.domain.services.module_service import ModuleService
from src.adapters.primary.streamlit_ui import login_page, theme
from src.adapters.primary.streamlit_ui.pages import (
    inicio,
    carga_archivo,
    usuarios,
    configuracion,
)

# Mapa de nombre de módulo → función render()
PAGE_REGISTRY = {
    "🏠 Inicio":            inicio.render,
    "📂 Carga de Archivos": carga_archivo.render,
    "👥 Usuarios":          usuarios.render,
    "⚙️ Configuración":    configuracion.render,
}


def run(auth_service: AuthPort, module_service: ModuleService):
    st.set_page_config(
        page_title="Mi App",
        page_icon="🔐",
        layout="wide",
    )

    # Inyectar tema Tokyo Night (se aplica en cada render)
    theme.inject()

    if "autenticado" not in st.session_state:
        st.session_state["autenticado"] = False

    if not st.session_state["autenticado"]:
        login_page.show_login(auth_service)
        return

    rol = st.session_state["rol"]
    modules = module_service.get_modules_for_role(rol)
    module_names = [m.name for m in modules]

    with st.sidebar:
        st.header(f"👤 {st.session_state['usuario']}")
        st.caption(f"Rol: {rol}")
        st.divider()
        seleccion = st.radio("Menú", module_names)
        st.divider()
        if st.button("🚪 Cerrar sesión", use_container_width=True):
            st.session_state.clear()
            st.rerun()

    render_fn = PAGE_REGISTRY.get(seleccion)
    if render_fn:
        render_fn()

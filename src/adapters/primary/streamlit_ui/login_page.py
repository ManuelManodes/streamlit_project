import streamlit as st
from src.ports.input.auth_port import AuthPort


def show_login(auth_service: AuthPort):
    st.title("🔐 Iniciar Sesión")

    with st.form("login_form"):
        username = st.text_input("Usuario")
        password = st.text_input("Contraseña", type="password")
        submit = st.form_submit_button("Entrar")

    if submit:
        user = auth_service.authenticate(username, password)
        if user:
            st.session_state["autenticado"] = True
            st.session_state["usuario"] = user.username
            st.session_state["rol"] = user.rol
            st.rerun()
        else:
            st.error("Usuario o contraseña incorrectos.")

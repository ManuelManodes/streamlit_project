import streamlit as st


def render():
    st.title("🏠 Inicio")
    st.write(f"Bienvenido, **{st.session_state['usuario']}**!")
    st.info(f"Tu rol es: **{st.session_state['rol']}**")

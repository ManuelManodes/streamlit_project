import streamlit as st
import pandas as pd
import numpy as np


def render():
    st.title("📊 Dashboard")
    st.markdown("Aquí irán los gráficos y métricas principales.")
    datos = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
    st.line_chart(datos)

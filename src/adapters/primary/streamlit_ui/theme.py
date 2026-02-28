"""
theme.py — Tema único: Tokyo Night (oscuro).
Se inyecta en la UI mediante st.markdown(unsafe_allow_html=True).
"""

# ── Paleta Tokyo Night ─────────────────────────────────────────────
_TN = {
    "bg":       "#1a1b26",
    "bg2":      "#16161e",
    "bg3":      "#24283b",
    "sidebar":  "#16161e",
    "border":   "#2f3549",
    "text":     "#c0caf5",
    "text2":    "#a9b1d6",
    "muted":    "#565f89",
    "primary":  "#7aa2f7",
    "tag_bg":   "#2d3f76",
    "tag_text": "#c0caf5",
    "success":  "#9ece6a",
    "warning":  "#e0af68",
    "danger":   "#f7768e",
    "input_bg": "#1e2030",
}

_p = _TN

DARK_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

/* ══════════════════════════════════════════════
   FUENTE GLOBAL — Inter (un solo lugar)
   ══════════════════════════════════════════════ */
*, *::before, *::after {{
    font-family: 'Inter', sans-serif !important;
    -webkit-font-smoothing: antialiased;
    box-sizing: border-box;
}}

/* ── Base — colores y fondo ─────────────────── */
html, body,
[data-testid="stApp"],
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {{
    background-color: {_p['bg']} !important;
    color: {_p['text']} !important;
}}

/* ── Main block ─────────────────────────────── */
[data-testid="stMainBlockContainer"],
.main .block-container {{
    background-color: {_p['bg']} !important;
    padding-top: 2rem !important;
    max-width: 100% !important;
}}

/* ── Sidebar ────────────────────────────────── */
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div {{
    background-color: {_p['sidebar']} !important;
    border-right: 1px solid {_p['border']} !important;
}}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div {{
    color: {_p['text2']} !important;
}}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {{
    color: {_p['text']} !important;
}}

/* ── Headings ───────────────────────────────── */
h1, h2, h3, h4, h5, h6 {{
    color: {_p['text']} !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
}}
h1 {{ font-size: 1.9rem !important; }}
h2 {{ font-size: 1.4rem !important; }}
h3 {{ font-size: 1.15rem !important; }}

/* ── Body text ──────────────────────────────── */
p, li {{
    color: {_p['text2']} !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
}}
label, .stMarkdown p {{
    color: {_p['text2']} !important;
    font-size: 0.9rem !important;
}}

/* ── Inputs y textareas ─────────────────────── */
input, textarea,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {{
    background-color: {_p['input_bg']} !important;
    color: {_p['text']} !important;
    border: 1px solid {_p['border']} !important;
    border-radius: 6px !important;
}}
input:focus, textarea:focus {{
    border-color: {_p['primary']} !important;
    box-shadow: 0 0 0 2px {_p['primary']}40 !important;
    outline: none !important;
}}

/* ── Selectboxes ────────────────────────────── */
[data-baseweb="select"] > div {{
    background-color: {_p['input_bg']} !important;
    border: 1px solid {_p['border']} !important;
    border-radius: 6px !important;
    color: {_p['text']} !important;
}}
[data-baseweb="select"] * {{
    color: {_p['text']} !important;
    background-color: transparent !important;
}}
[data-baseweb="popover"] ul,
[data-baseweb="menu"] {{
    background-color: {_p['bg3']} !important;
    border: 1px solid {_p['border']} !important;
}}
[data-baseweb="menu"] li:hover {{
    background-color: {_p['border']} !important;
}}

/* ── Multiselect tags ───────────────────────── */
[data-baseweb="tag"] {{
    background-color: {_p['tag_bg']} !important;
    border: 1px solid {_p['primary']}66 !important;
    border-radius: 4px !important;
}}
[data-baseweb="tag"] span {{
    color: {_p['tag_text']} !important;
}}
[data-baseweb="tag"] [role="button"] {{
    color: {_p['muted']} !important;
}}
[data-baseweb="tag"] [role="button"]:hover {{
    color: {_p['text']} !important;
}}

/* ── Botones — todos los tipos ──────────────── */
/* Selector unificado: st.button, st.download_button,
   st.form_submit_button, "Browse files" del file_uploader  */
.stButton > button,
.stDownloadButton > button,
[data-testid="stDownloadButton"] > button,
[data-testid="stFormSubmitButton"] > button,
[data-testid="stBaseButton-secondary"],
[data-testid="stFileUploader"] button {{
    background-color: {_p['bg3']} !important;
    color: {_p['text2']} !important;
    border: 1px solid {_p['border']} !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
    transition: all 0.15s ease !important;
}}
.stButton > button:hover,
.stDownloadButton > button:hover,
[data-testid="stDownloadButton"] > button:hover,
[data-testid="stBaseButton-secondary"]:hover,
[data-testid="stFileUploader"] button:hover {{
    border-color: {_p['primary']} !important;
    color: {_p['primary']} !important;
    background-color: {_p['primary']}18 !important;
}}
/* Botón primario (st.button type="primary") */
.stButton > button[kind="primary"],
[data-testid="stBaseButton-primary"] {{
    background-color: #2a3f6f !important;
    color: #a9c5f7 !important;
    border: 1px solid #3d5a99 !important;
    font-weight: 500 !important;
}}
.stButton > button[kind="primary"]:hover,
[data-testid="stBaseButton-primary"]:hover {{
    background-color: #344e85 !important;
    color: #c0d8ff !important;
    border-color: #5a7abf !important;
}}

/* ── File uploader — zona de arrastre ───────── */
[data-testid="stFileUploaderDropzone"],
[data-testid="stFileUploader"] section,
[data-testid="stFileUploader"] > div {{
    background-color: {_p['bg3']} !important;
    border: 2px dashed {_p['border']} !important;
    border-radius: 10px !important;
    transition: border-color 0.2s !important;
}}
[data-testid="stFileUploaderDropzone"]:hover,
[data-testid="stFileUploader"] section:hover {{
    border-color: {_p['primary']} !important;
}}
[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] p {{
    color: {_p['text2']} !important;
}}

/* ── Containers con borde ───────────────────── */
[data-testid="stContainer"] > div:first-child {{
    background-color: {_p['bg3']} !important;
    border: 1px solid {_p['border']} !important;
    border-radius: 12px !important;
    padding: 1.25rem !important;
}}

/* ── DataFrames ─────────────────────────────── */
[data-testid="stDataFrame"] {{
    border: 1px solid {_p['border']} !important;
    border-radius: 8px !important;
    overflow: hidden !important;
}}
[data-testid="stDataFrame"] iframe {{
    border-radius: 8px !important;
}}

/* ── Métricas ───────────────────────────────── */
[data-testid="stMetric"] {{
    background-color: {_p['bg3']} !important;
    border: 1px solid {_p['border']} !important;
    border-radius: 10px !important;
    padding: 1rem 1.25rem !important;
}}
[data-testid="stMetricValue"] {{
    color: {_p['primary']} !important;
    font-weight: 700 !important;
}}
[data-testid="stMetricLabel"] {{
    color: {_p['muted']} !important;
}}

/* ── Alertas ────────────────────────────────── */
[data-testid="stNotification"],
div[data-baseweb="notification"] {{
    border-radius: 8px !important;
}}

/* ── Radio buttons — estilo limpio ───────────── */
[data-testid="stRadio"] label {{
    color: {_p['text2']} !important;
    cursor: pointer !important;
    transition: color 0.15s !important;
}}
[data-testid="stRadio"] label:hover {{
    color: {_p['text']} !important;
}}
/* Radio seleccionado */
[data-testid="stRadio"] label:has(input:checked) {{
    color: {_p['text']} !important;
    font-weight: 500 !important;
}}

/* ── Checkbox ───────────────────────────────── */
[data-testid="stCheckbox"] label {{
    color: {_p['text2']} !important;
}}

/* ── Tabs ───────────────────────────────────── */
[data-baseweb="tab-list"] {{
    background-color: transparent !important;
    border-bottom: 1px solid {_p['border']} !important;
    gap: 0.5rem !important;
}}
[data-baseweb="tab"] {{
    background-color: transparent !important;
    color: {_p['muted']} !important;
    border-radius: 6px 6px 0 0 !important;
    padding: 0.5rem 1rem !important;
}}
[data-baseweb="tab"]:hover {{
    color: {_p['text']} !important;
    background-color: {_p['border']}66 !important;
}}
[aria-selected="true"][data-baseweb="tab"] {{
    color: {_p['primary']} !important;
    border-bottom: 2px solid {_p['primary']} !important;
    background-color: transparent !important;
}}
[data-baseweb="tab-panel"] {{
    background-color: transparent !important;
    padding-top: 1.25rem !important;
}}

/* ── Divider ────────────────────────────────── */
hr {{
    border-color: {_p['border']} !important;
    margin: 1rem 0 !important;
}}

/* ── Caption / small text ───────────────────── */
small, [data-testid="stCaptionContainer"] {{
    color: {_p['muted']} !important;
    font-size: 0.83rem !important;
}}

/* ── Código inline ──────────────────────────── */
/* Normaliza la fuente a Inter — mismo estilo que el resto del texto
   pero con fondo sutil para mantener la distinción visual           */
code, .stMarkdown code {{
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88em !important;
    font-weight: 500 !important;
    background-color: {_p['bg3']} !important;
    color: {_p['primary']} !important;
    border: 1px solid {_p['border']} !important;
    border-radius: 4px !important;
    padding: 0.1em 0.45em !important;
}}

/* ── Scrollbar ──────────────────────────────── */
::-webkit-scrollbar {{ width: 5px; height: 5px; }}
::-webkit-scrollbar-track {{ background: {_p['bg']}; }}
::-webkit-scrollbar-thumb {{
    background: {_p['border']};
    border-radius: 4px;
}}
::-webkit-scrollbar-thumb:hover {{ background: {_p['muted']}; }}
</style>
"""


def inject():
    """Inyecta el CSS de Tokyo Night. Llamar al inicio de cada render."""
    import streamlit as st
    st.markdown(DARK_CSS, unsafe_allow_html=True)

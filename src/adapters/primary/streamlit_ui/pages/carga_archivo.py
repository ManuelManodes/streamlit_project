"""
Módulo de Automatización — UX orientado a tareas.

Cada "acción" es una tarjeta con:
  - Nombre de la tarea (el botón)
  - Descripción de lo que hará
  - Carga de archivos necesarios
  - Un único botón que ejecuta todo

Para agregar una nueva acción: crea una función con el decorador @accion(...)
"""
import io
import pandas as pd
import streamlit as st
from src.adapters.secondary import consolidation_repo


# ─────────────────────────────────────────────────────────────────────
# Registro de acciones
# ─────────────────────────────────────────────────────────────────────

_ACCIONES: list[dict] = []


def accion(nombre: str, descripcion: str, emoji: str = "⚙️"):
    """Decorador para registrar una acción como tarjeta en la UI."""
    def decorator(fn):
        _ACCIONES.append({
            "nombre":      nombre,
            "descripcion": descripcion,
            "emoji":       emoji,
            "fn":          fn,
        })
        return fn
    return decorator


# ─────────────────────────────────────────────────────────────────────
# Helper: lector de CSV
# ─────────────────────────────────────────────────────────────────────

def _leer_csv(label: str, key: str) -> pd.DataFrame | None:
    archivo = st.file_uploader(label, type=["csv"], key=key)
    if archivo is None:
        return None
    try:
        return pd.read_csv(archivo)
    except Exception as e:
        st.error(f"Error al leer el archivo: {e}")
        return None


def _boton_descarga(df: pd.DataFrame, nombre_base: str):
    col1, col2 = st.columns(2)
    col1.download_button(
        "⬇️ Descargar CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=f"{nombre_base}.csv",
        mime="text/csv",
    )
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as w:
        df.to_excel(w, index=False)
    col2.download_button(
        "⬇️ Descargar Excel",
        data=buf.getvalue(),
        file_name=f"{nombre_base}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


# ─────────────────────────────────────────────────────────────────────
# ACCIONES REGISTRADAS
# ─────────────────────────────────────────────────────────────────────

@accion(
    nombre="Asignar Descripción al Inventario",
    descripcion=(
        "Cruza el inventario con la base maestra usando 'ID_Producto' como clave "
        "y agrega automáticamente las columnas de descripción a cada fila. "
        "Las filas sin coincidencia quedan marcadas como 'Sin descripción'."
    ),
    emoji="🏷️",
)
def asignar_descripcion():
    # ── Columnas requeridas (fijas) ──────────────────────────────────
    CLAVE = "ID_Producto"
    COLS_REQUERIDAS_INV  = {"ID_Registro", "ID_Producto", "Almacen", "Cantidad_Fisica",
                            "Ubicacion_Pasillo", "Ultima_Actualizacion"}
    COLS_REQUERIDAS_BASE = {"ID_Producto", "Nombre_Producto", "Categoria",
                            "Unidad_Medida", "Precio_Referencia", "Codigo_Barras"}

    # ── Carga de archivos ────────────────────────────────────────────
    col1, col2 = st.columns(2)
    with col1:
        df_inv  = _leer_csv("📦 Inventario", key="ad_inv")
    with col2:
        df_base = _leer_csv("📚 Base Maestra", key="ad_base")

    if df_inv is None or df_base is None:
        return

    # ── Validación de encabezados ────────────────────────────────────
    errores = []

    faltantes_inv = COLS_REQUERIDAS_INV - set(df_inv.columns)
    if faltantes_inv:
        errores.append(
            f"**Inventario** — columnas faltantes: `{'`, `'.join(sorted(faltantes_inv))}`"
        )

    faltantes_base = COLS_REQUERIDAS_BASE - set(df_base.columns)
    if faltantes_base:
        errores.append(
            f"**Base Maestra** — columnas faltantes: `{'`, `'.join(sorted(faltantes_base))}`"
        )

    if errores:
        st.error("❌ Los archivos no tienen la estructura esperada:")
        for e in errores:
            st.markdown(f"- {e}")
        with st.expander("Ver estructura requerida"):
            c1, c2 = st.columns(2)
            c1.markdown("**Inventario**\n" + "\n".join(f"- `{c}`" for c in sorted(COLS_REQUERIDAS_INV)))
            c2.markdown("**Base Maestra**\n" + "\n".join(f"- `{c}`" for c in sorted(COLS_REQUERIDAS_BASE)))
        return

    # ── Vista previa de encabezados validados ────────────────────────
    cols_agregar = [c for c in df_base.columns if c != CLAVE]
    st.info(
        f"✅ Encabezados validados. Se agregarán las columnas: "
        f"{', '.join(f'`{c}`' for c in cols_agregar)}"
    )

    # ── Botón de ejecución ───────────────────────────────────────────
    if st.button("🏷️ Asignar Descripción", type="primary", use_container_width=True):
        lookup    = df_base[[CLAVE] + cols_agregar].drop_duplicates(subset=[CLAVE])
        resultado = df_inv.merge(lookup, on=CLAVE, how="left")
        for c in cols_agregar:
            resultado[c] = resultado[c].fillna("Sin descripción")

        sin_match = (resultado[cols_agregar[0]] == "Sin descripción").sum()
        st.success(f"✅ Descripción asignada a **{len(resultado) - sin_match}** filas.")
        if sin_match:
            st.warning(f"⚠️ {sin_match} fila(s) sin coincidencia — marcadas como 'Sin descripción'.")

        # ── Consolidación acumulativa ────────────────────────────────
        ruta = consolidation_repo.consolidar(resultado, "Asignar Descripción")
        historial = consolidation_repo.leer_historial()
        st.info(
            f"📁 Resultado guardado en `data/historial_cruce.csv` — "
            f"el archivo acumula **{len(historial)}** fila(s) en total."
        )

        st.dataframe(resultado, use_container_width=True)
        _boton_descarga(resultado, "inventario_con_descripcion")



@accion(
    nombre="Buscar Valor en Archivo",
    descripcion=(
        "Busca un texto o valor en cualquier columna de un CSV y obtén "
        "todas las filas que coincidan. Puedes buscar en una o varias columnas a la vez. "
        "Útil para encontrar un producto, cliente o código rápidamente."
    ),
    emoji="🔍",
)
def buscar_valor():
    df = _leer_csv("📄 Archivo donde buscar", key="bv_arch")
    if df is None:
        return

    col1, col2 = st.columns(2)
    texto = col1.text_input("¿Qué deseas buscar?", placeholder="Ej: PRD-003")
    columnas = col2.multiselect(
        "¿En qué columnas?",
        df.columns.tolist(),
        default=df.columns.tolist(),
    )
    exacta = st.checkbox("Solo coincidencia exacta (sin incluir parciales)", value=False)

    if st.button("🔍 Buscar", type="primary", use_container_width=True):
        if not texto:
            st.warning("Escribe un valor para buscar.")
            return
        mask = pd.Series([False] * len(df))
        for col in columnas:
            col_str = df[col].astype(str)
            if exacta:
                mask |= col_str == texto
            else:
                mask |= col_str.str.contains(texto, case=False, na=False)
        resultado = df[mask]
        st.success(f"✅ **{len(resultado)}** filas encontradas para '{texto}'.")
        st.dataframe(resultado, use_container_width=True)
        if len(resultado):
            _boton_descarga(resultado, "busqueda_resultado")


# ─────────────────────────────────────────────────────────────────────
# Render principal — tarjetas de acciones
# ─────────────────────────────────────────────────────────────────────

def render():
    st.title("⚙️ Automatización de Datos")
    st.markdown("Selecciona una acción, carga los archivos y ejecuta la tarea con un clic.")
    st.divider()

    # ── Selector de acción como calugas (botones reales) ─────────────
    if "accion_idx" not in st.session_state:
        st.session_state["accion_idx"] = 0

    st.caption("¿Qué deseas hacer?")
    cols = st.columns(len(_ACCIONES))
    for i, (a, col) in enumerate(zip(_ACCIONES, cols)):
        seleccionada = st.session_state["accion_idx"] == i
        if col.button(
            f"{a['emoji']} {a['nombre']}",
            key=f"accion_btn_{i}",
            use_container_width=True,
            type="primary" if seleccionada else "secondary",
        ):
            st.session_state["accion_idx"] = i
            st.rerun()

    accion_sel = _ACCIONES[st.session_state["accion_idx"]]

    st.divider()

    # ── Tarjeta de la acción seleccionada ───────────────────────────
    with st.container(border=True):
        st.subheader(f"{accion_sel['emoji']} {accion_sel['nombre']}")
        st.caption(accion_sel["descripcion"])
        st.markdown("")
        accion_sel["fn"]()

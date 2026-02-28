"""
consolidation_repo.py — Adaptador secundario para consolidar resultados de cruces.

Guarda cada ejecución en data/historial_cruce.csv dentro del proyecto,
añadiendo una columna 'Fecha_Ejecucion' con el timestamp de la ejecución.
"""
import os
from datetime import datetime
import pandas as pd

# Directorio de datos dentro del proyecto (auto/data/)
# Ruta: secondary/ → adapters/ → src/ → auto/  (3 niveles)
_PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
_DATA_DIR = os.path.join(_PROJECT_ROOT, "data")
_HISTORIAL_PATH = os.path.join(_DATA_DIR, "historial_cruce.csv")


def consolidar(df: pd.DataFrame, accion: str) -> str:
    """
    Agrega el DataFrame al historial de ejecuciones.

    Añade las columnas:
        - Fecha_Ejecucion: timestamp de la ejecución (YYYY-MM-DD HH:MM:SS)
        - Accion:          nombre de la acción ejecutada

    Retorna la ruta del archivo consolidado.
    """
    os.makedirs(_DATA_DIR, exist_ok=True)

    registro = df.copy()
    registro.insert(0, "Fecha_Ejecucion", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    registro.insert(1, "Accion", accion)

    if os.path.exists(_HISTORIAL_PATH):
        existente = pd.read_csv(_HISTORIAL_PATH)
        consolidado = pd.concat([existente, registro], ignore_index=True)
    else:
        consolidado = registro

    consolidado.to_csv(_HISTORIAL_PATH, index=False)
    return _HISTORIAL_PATH


def leer_historial() -> pd.DataFrame | None:
    """Retorna el historial completo o None si no existe."""
    if not os.path.exists(_HISTORIAL_PATH):
        return None
    return pd.read_csv(_HISTORIAL_PATH)

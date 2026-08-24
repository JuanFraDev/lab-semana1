import pandas as pd
import numpy as np

# 1. CARGAR
def cargar(url, na_values=None):
    """
    Carga un archivo CSV desde una URL.

    na_values permite indicar valores adicionales
    que deben interpretarse como datos faltantes.
    """
    df = pd.read_csv(url, na_values=na_values)
    return df

# 2. REPORTE DE NULOS
def reporte_nulos(df):
    """
    Genera un DataFrame con:
    - cantidad de valores nulos
    - porcentaje de valores nulos

    Ordenado de mayor a menor porcentaje.
    """
    reporte = pd.DataFrame({
        "nulos": df.isnull().sum(),
        "porcentaje_nulos": (df.isnull().sum() / len(df)) * 100
    })

    reporte = reporte.sort_values(
        by="porcentaje_nulos",
        ascending=False
    )

    return reporte
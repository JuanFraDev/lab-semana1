import numpy as np


def filtrar(df, columna, umbral):
    """Devuelve las filas cuyo valor en columna sea mayor que umbral."""
    return df[df[columna] > umbral]

def resumen_por_grupo(df, col_grupo, cols_num):
    """Calcula media, desviación estándar y conteo por grupo."""
    return df.groupby(col_grupo)[cols_num].agg(["mean", "std", "count"])

def zscore(matriz):
    """Normaliza una matriz 2D por columnas."""
    return (matriz - matriz.mean(axis=0)) / matriz.std(axis=0)
def top_k(df, columna, k):
    """Devuelve los k registros con mayor valor en una columna."""
    indices = np.argsort(df[columna].to_numpy())[-k:][::-1]
    return df.iloc[indices]
def recta_minimos_cuadrados(x, y):
    """Ajusta y = a*x + b y devuelve (a, b)."""
    x = np.asarray(x)
    y = np.asarray(y)

    matriz_diseno = np.column_stack((x, np.ones(len(x))))
    a, b = np.linalg.lstsq(matriz_diseno, y, rcond=None)[0]

    return a, b
import pandas as pd
import numpy as np
from pathlib import Path
import kagglehub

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

# 3. LIMPIEZA DEL DF
def limpiar(df):
    # Trabajar sobre una copia para no modificar el DataFrame original
    df = df.copy()

    # 1. Reemplazar valores infinitos por NaN
    df = df.replace([np.inf, -np.inf], np.nan)

    # 2. Eliminar registros duplicados
    df = df.drop_duplicates()

    # 3. Limpiar columnas de texto
    columnas_texto = df.select_dtypes(
        include=["object", "string"]
    ).columns

    for columna in columnas_texto:
        df[columna] = df[columna].str.strip().str.lower()

    # 4. Eliminar Cabin: 78.23 % de valores nulos
    df = df.drop(columns=["Cabin"])

    # 5. Completar Age con su mediana
    # Age tiene 20.57 % de nulos.
    # La mediana (27) es más robusta que la media (30.27)
    df["Age"] = df["Age"].fillna(
        df["Age"].median()
    )

    # 6. Eliminar la fila que tiene Fare nulo
    # Solo representa el 0.24 % de los registros
    df = df.dropna(subset=["Fare"])

    # 7. Reiniciar índice después de eliminar registros
    df = df.reset_index(drop=True)

    return df

# 4. GUARDADO EN FORMATO PARQUET
def guardar(df, ruta):
    # Crear la carpeta si todavía no existe
    ruta = Path(ruta)
    ruta.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Guardar en formato Parquet
    df.to_parquet(
        ruta,
        index=False
    )

# EJECUTAR DESDE ESTE ARCHIVO
if __name__ == "__main__":

    # Descargar dataset desde Kaggle
    path = kagglehub.dataset_download(
        "brendan45774/test-file"
    )

    # Archivo CSV dentro del dataset
    archivo_csv = Path(path) / "tested.csv"

    # Cargar
    df = cargar(
        archivo_csv,
        na_values=["?", "", "NA", "N/A"]
    )

    print("\n===== REPORTE DE NULOS ORIGINAL =====")
    print(reporte_nulos(df))

    # Limpiar
    df_limpio = limpiar(df)

    print("\n===== REPORTE DE NULOS DESPUÉS DE LIMPIAR =====")
    print(reporte_nulos(df_limpio))

    print("\n===== DIMENSIONES FINALES =====")
    print(df_limpio.shape)

    # Guardar
    guardar(
        df_limpio,
        "data/limpio.parquet"
    )

    print("\nArchivo generado correctamente:")
    print("data/limpio.parquet")
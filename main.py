import kagglehub
from pathlib import Path

from src.carga import cargar, reporte_nulos, limpiar


# Se recurre a las librerías de Kaggle para traer el dataset
# obteniendo un path local temporal
path = kagglehub.dataset_download(
    "brendan45774/test-file"
)

# Se guarda la ruta completa del dataset en la variable
archivo_csv = Path(path) / "tested.csv"

# Se usa la primera función definida para crear el dataframe
df = cargar(
    archivo_csv,
    na_values=["?", "", "NA", "N/A"]
)

# Se muestran diferentes caracterísitcas del dataframe
# Importantes para tomar una futura desición frente a la limpieza de datos
print("\n===== DIMENSIONES =====")
print(df.shape)

print("\n===== PRIMERAS 5 FILAS =====")
print(df.head())

print("\n===== TIPOS DE DATOS =====")
print(df.dtypes)

# Se aplica la segunda función creada para analizar los nulos en cada columna
# Para poder tomar una desición acertada sobre la limpieza (con criterio)
print("\n===== REPORTE DE NULOS =====")
print(reporte_nulos(df))

# Análisis de filas duplicadas
print("\n===== FILAS DUPLICADAS =====")
print(df.duplicated().sum())

# Análisis para toma de desiciones de la columna Age
print("\n===== ANÁLISIS DE AGE =====")
print(df["Age"].describe())

print("\nMedia:")
print(df["Age"].mean())

print("\nMediana:")
print(df["Age"].median())

# Aplicar limpieza
df_limpio = limpiar(df)


print("\n===== DIMENSIONES DESPUÉS DE LIMPIAR =====")
print(df_limpio.shape)


print("\n===== REPORTE DE NULOS DESPUÉS DE LIMPIAR =====")
print(reporte_nulos(df_limpio))


print("\n===== FILAS DUPLICADAS DESPUÉS DE LIMPIAR =====")
print(df_limpio.duplicated().sum())


print("\n===== PRIMERAS 5 FILAS DEL DATASET LIMPIO =====")
print(df_limpio.head())
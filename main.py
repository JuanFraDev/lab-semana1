from pathlib import Path
import kagglehub
import matplotlib.pyplot as plt
import numpy as np

from src.carga import cargar, reporte_nulos, limpiar, guardar
from src.analisis import resumen_por_grupo, top_k, recta_minimos_cuadrados


def main():
    # 1. Cargar dataset crudo y generar reporte de nulos
    print("=" * 60)
    print("1. REPORTE DE NULOS DEL DATASET CRUDO (ANTES DE LIMPIAR)")
    print("=" * 60)
    path = kagglehub.dataset_download("brendan45774/test-file")
    archivo_csv = Path(path) / "tested.csv"
    df_crudo = cargar(archivo_csv, na_values=["?", "", "NA", "N/A"])

    print(reporte_nulos(df_crudo))

    # 2. Limpieza del dataset y guardado en parquet
    df_limpio = limpiar(df_crudo)
    guardar(df_limpio, "data/limpio.parquet")
    print("\nDataset limpio guardado exitosamente en 'data/limpio.parquet'.")

    # 3. Resumen por grupo sobre el dataset limpio
    print("\n" + "=" * 60)
    print("2. RESUMEN POR GRUPO (SUPERVIVENCIA Y TARIFA POR CLASE)")
    print("=" * 60)
    resumen = resumen_por_grupo(df_limpio, "Pclass", ["Survived", "Fare"])
    print(resumen)

    # 4. Top 5 registros con mayor tarifa (top_k)
    print("\n" + "=" * 60)
    print("3. TOP 5 REGISTROS CON MAYOR TARIFA (top_k)")
    print("=" * 60)
    top_5 = top_k(df_limpio, "Fare", 5)
    print(top_5[["PassengerId", "Name", "Pclass", "Age", "Fare", "Survived"]])

    # 5. Recta de mínimos cuadrados (Age vs Fare)
    print("\n" + "=" * 60)
    print("4. RECTA DE MÍNIMOS CUADRADOS (Age vs Fare)")
    print("=" * 60)
    x = df_limpio["Age"].to_numpy()
    y = df_limpio["Fare"].to_numpy()
    a, b = recta_minimos_cuadrados(x, y)
    print(f"Pendiente (a)  : {a:.4f}")
    print(f"Intercepto (b) : {b:.4f}")
    print(f"Ecuación recta : Fare = {a:.4f} * Age + {b:.4f}")

    # 6. Gráfico guardado con plt.savefig("figura.png")
    print("\n" + "=" * 60)
    print("5. GENERANDO GRÁFICO (figura.png)")
    print("=" * 60)
    plt.figure(figsize=(9, 5))
    plt.scatter(x, y, alpha=0.5, color="#1f77b4", label="Pasajeros", edgecolors="none")

    # Línea de regresión
    x_recta = np.linspace(x.min(), x.max(), 100)
    y_recta = a * x_recta + b
    plt.plot(x_recta, y_recta, color="#d62728", linewidth=2, label=f"Ajuste: y = {a:.2f}x + {b:.2f}")

    plt.title("Regresión por Mínimos Cuadrados: Edad vs Tarifa (Titanic)", fontsize=13)
    plt.xlabel("Edad (Age)", fontsize=11)
    plt.ylabel("Tarifa (Fare)", fontsize=11)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("figura.png", dpi=150)
    plt.close()
    print("Gráfico generado y guardado correctamente como 'figura.png'.")
    print("=" * 60)


if __name__ == "__main__":
    main()
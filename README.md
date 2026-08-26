 # Lab Semana 1 -   Titanic dataset
 - Persona A: Juan Donoso
 - Persona B: Daniel Pozo
 - Dataset: <https://www.kaggle.com/datasets/brendan45774/test-file>
 - Tarea: clasificacion  Variable objetivo: Survived
 
## Como correr
 
    uv sync
    uv run pytest -q
    uv run python main.py
 
## Hallazgos
## Hallazgos
# - (A) Se ha hallado que el dataset presenta problemas de completitud concentrados principalmente en las variables `Cabin` y `Age`. `Cabin` contiene 327 valores nulos (78,23 % de los registros), por lo que se decidió eliminar esta variable debido a la limitada información disponible. `Age` presenta 86 valores nulos (20,57 %), que fueron completados utilizando la mediana (27 años en este caso) para evitar perder una proporción significativa de observaciones. Adicionalmente, `Fare` contiene un único valor nulo (0,24 %), cuya fila fue eliminada por representar una pérdida mínima del conjunto de datos. No se identificaron registros duplicados.

## Decisiones de limpieza

# 1. Se decide eliminar por completo la columna "Cabin" ya que tiene el 78.23% de los datos nulos, por lo que la información disponible es insuficiente para realizar una imputación confiable. 

# 2. En base al reporte de nulos obtenido se decidió eliminar el único registro (toda la fila) que tenía un valor nulo en la columna "Fare" su eliminación apenas implicaría una afectación del 0.24% de relevancia frente a la ottalidad de los datos con lo cual se puede considerar irrelevante.

# 3. En base al primer reporte la columna Age tiene un 20.57% de datos nulos, con lo cual no es suficiente como para considerar elimnar la columna, además de que es una variable que nos puede resultar bastante beneficiosa de considerar con respecto a la varianble objetivo, se procederá a realizar el análisis correspondeinte para determinar la mejor manera de completar los datos faltantes. 

# 3.1 En base al análisis realizado la diferencia entre media (30,27) y mediana (27) nos indica que la distribución no es perfectamente simétrica. Además, las edades altas empujan la media hacia arriba (Q1: 21 años; Q3: 39 años; Máximo: 76 años). Por eso, para imputar los 86 valores faltantes, se tomará la mediana y no la media.

# En conclusión: 
# Comlumna "Cabin" - Eliminada por 327 nulos (78,23 %)
# Columna "Age" - Se complita con la mediana (27) debido a 86 nulos (20,57 %) y todo el análisis explicado previamente
# Columna "Fare" - Eliminar la fila por 1 nulo (0,24 %)
# No existen duplicados

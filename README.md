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
(B) El análisis por grupos muestra una fuerte disparidad en la tasa de supervivencia según la clase, alcanzando un 63% en primera clase frente a un 24% en tercera clase.

## Decisiones de limpieza

## Preguntas de investigación
### Pregunta 1
¿Por qué `uv sync` puede reconstruir el entorno aunque `.venv/` no esté versionado en el repositorio? ¿Qué archivo se lo permite y qué guarda exactamente ese archivo?
- **Respuesta:** Lo permite el archivo `uv.lock`. Este archivo almacena de forma determinista el árbol de dependencias resueltas, fijando versiones exactas, hashes criptográficos de integridad y metadatos de plataforma, lo que permite recrear el entorno idéntico sin subir la carpeta `.venv/`.
### Pregunta 2
¿Qué diferencia hay entre correr `pytest` a secas y `uv run pytest`?
- **Respuesta:** Correr `pytest` a secas ejecuta el comando en el entorno global del sistema (o falla si el entorno no fue activado manualmente). `uv run pytest` asegura que las pruebas se ejecuten dentro del entorno virtual reproducible (`.venv`) con las dependencias exactas del proyecto.
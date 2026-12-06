r"""Demo del episodio 01: ¿estoy usando el Python del .venv y están instaladas las bibliotecas?
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep01\demo.py
"""
import sys
import platform
from importlib import import_module, metadata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]

# Para qué usa NexuZ cada biblioteca de requirements.txt
PARA_QUE = {
    "numpy": "arreglos de números",
    "scipy": "matemáticas (la usa scikit-learn por dentro)",
    "pandas": "tablas de datos",
    "scikit-learn": "TF-IDF y K-means",
    "nltk": "palabras vacías (stopwords)",
    "httpx": "hablar con OpenAlex por internet",
    "python-dotenv": "leer claves del archivo .env",
    "matplotlib": "dibujar el mapa 2D",
    "joblib": "guardar y cargar modelos",
    "ollama": "hablar con el LLM local",
}

print("Python:", platform.python_version())
print("Ejecutable:", Path(sys.executable).relative_to(RAIZ) if RAIZ in Path(sys.executable).parents else sys.executable)
print("¿Dentro del .venv?", sys.prefix != sys.base_prefix)
print()
print("Bibliotecas de requirements.txt:")
for linea in (RAIZ / "requirements.txt").read_text(encoding="utf-8").split():
    version = metadata.version(linea)
    print(f"  {linea:<14} {version:<8} {PARA_QUE[linea]}")

# Prueba de que se pueden importar
for modulo in ["numpy", "pandas", "sklearn", "httpx"]:
    import_module(modulo)
print()
print("Importar numpy, pandas, sklearn y httpx: sin errores")

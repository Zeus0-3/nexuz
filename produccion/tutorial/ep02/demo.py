r"""Demo del episodio 02: revisa .env, .gitignore, la caché de OpenAlex y Ollama (sin gastar saldo).
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep02\demo.py"""
import hashlib
import json
import sys
from pathlib import Path

import httpx

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
from pasos import paso1_buscar as p1  # noqa: E402  (carga .env con load_dotenv)
from v3.fuentes import openalex as oa  # noqa: E402

print("1) Archivos de configuración")
ejemplo = (RAIZ / ".env.example").read_text(encoding="utf-8").splitlines()
print("   .env.example, línea de la clave:", [l for l in ejemplo if l.startswith("OPENALEX_API_KEY")][0])
print("   ¿existe .env?", (RAIZ / ".env").exists())
print("   ¿tiene clave puesta? (no se muestra)", "sí" if p1.CLAVE else "no")
ignorados = (RAIZ / ".gitignore").read_text(encoding="utf-8").splitlines()
print("   ¿.env está en .gitignore?", ".env" in ignorados)

print("\n2) Una consulta a OpenAlex, leída de la caché (0 llamadas, 0 USD)")
consulta = json.loads((RAIZ / "evaluacion" / "temas.json").read_text(encoding="utf-8"))[0]["consulta"]
print("   consulta:", consulta)
FILTROS = {"modo": "cientifico", "tipo": "articulo"}   # los mismos de la evaluación
# Misma huella que usa v3.fuentes.pedir: si el archivo existe, no se llama a la red
parametros = {"search.title_and_abstract": consulta, "filter": oa.armar_filtro(FILTROS), "per_page": 100, "select": oa.CAMPOS}
huella = hashlib.sha1(json.dumps(["openalex", p1.URL, parametros], sort_keys=True).encode()).hexdigest()
if (p1.CACHE / f"openalex_{huella}.json").exists():
    obras = oa.buscar(consulta, FILTROS, 100)
    print(f"   artículos en caché: {len(obras)}")
    for o in obras[:3]:
        print(f"   - ({o['anio']}) {o['titulo'][:70]}")
else:
    print("   (esta consulta no está en la caché; no se pregunta a la red)")

print("\n3) Ollama (LLM local) en http://localhost:11434")
try:
    modelos = httpx.get("http://localhost:11434/api/tags", timeout=5).json()["models"]
    for m in modelos:
        print("   modelo instalado:", m["name"], "-", m["details"]["parameter_size"])
except Exception as e:
    print("   Ollama no responde:", type(e).__name__)

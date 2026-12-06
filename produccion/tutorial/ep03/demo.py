r"""Demo del episodio 03: qué hacen paso1_buscar.py y v3/fuentes/openalex.py.
Solo usa la caché (no gasta saldo de OpenAlex).
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep03\demo.py"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from pasos.paso1_buscar import CACHE, URL, CAMPOS, reconstruir_resumen
from v3.fuentes import openalex

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'
FILTROS = {"tipo": "articulo"}

print("1) La dirección de OpenAlex:", URL)
print("   Algunos campos que pedimos:", CAMPOS.split(",")[:4])

print("\n2) Reconstruir un resumen desde el índice invertido (ejemplo pequeño)")
indice = {"La": [0], "tierra": [1], "enfría": [2], "el": [3], "aire": [4]}
print("   índice:", indice)
print("   resumen:", reconstruir_resumen(indice))

print("\n3) Cómo se arma el filtro")
print("   solo artículos:", openalex.armar_filtro(FILTROS))
print("   desde 2020, abiertos:", openalex.armar_filtro({"desde": 2020, "abierto": True}))

print("\n4) Buscar la consulta de geotermia (solo con caché)")
parametros = {"search.title_and_abstract": CONSULTA, "filter": openalex.armar_filtro(FILTROS),
              "per_page": 100, "select": openalex.CAMPOS}
hash_ = hashlib.sha1(json.dumps(["openalex", URL, parametros], sort_keys=True).encode()).hexdigest()
hay = (CACHE / f"openalex_{hash_}.json").exists()
print("   ¿Existe la caché?", hay)
if not hay:
    raise SystemExit("No hay caché; no se hace la búsqueda para no gastar saldo.")
registros = openalex.buscar(CONSULTA, FILTROS, 100)
print("   Artículos recibidos:", len(registros))
primero = registros[0]
for llave in ("posicion_openalex", "titulo", "anio", "fuente", "idioma", "doi", "tipo", "acceso_abierto"):
    print(f"   {llave}: {primero[llave]}")
print("   autores:", primero["autores"][:3])
print("   resumen (primeros 200 caracteres):", primero["resumen"][:200])
con_resumen = sum(1 for r in registros if r["resumen"])
print("   Con resumen reconstruido:", con_resumen, "de", len(registros))

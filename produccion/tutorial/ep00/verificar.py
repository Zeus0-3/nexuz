r"""Comprueba que explicaciones.json coincide con NexuZ.bat y que el .qmd tiene sus anotaciones completas.
Se corre desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep00\verificar.py"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
exp = json.loads((Path(__file__).parent / "explicaciones.json").read_text(encoding="utf-8"))
lineas = (RAIZ / exp["archivo"]).read_text(encoding="utf-8").splitlines()
qmd = (RAIZ / "libros/curso/ep00-bienvenida.qmd").read_text(encoding="utf-8")
errores = []

for b in exp["bloques"]:
    for p in b["pasos"]:
        n = p["linea"]
        if not (b["desde"] <= n <= b["hasta"]):
            errores.append(f"línea {n} fuera del bloque {b['desde']}-{b['hasta']}")
        if n > len(lineas) or lineas[n - 1] != p["codigo"]:
            errores.append(f"línea {n}: el archivo dice {lineas[n-1:n]!r}, el json {p['codigo']!r}")

# anotaciones del .qmd: cada "# <n>" tiene su punto "n." debajo
bloque = re.search(r"```bash\n(.*?)```\n(.*?)\n\n", qmd, re.S)
marcas = re.findall(r"# <(\d+)>", bloque.group(1))
puntos = re.findall(r"^(\d+)\. ", bloque.group(2), re.M)
if marcas != puntos or len(marcas) != sum(len(b["pasos"]) for b in exp["bloques"]):
    errores.append(f"anotaciones {marcas} vs puntos {puntos}")
for p in exp["bloques"][0]["pasos"]:
    if p["codigo"] not in bloque.group(1):
        errores.append(f"el .qmd no muestra {p['codigo']!r}")

print("\n".join(errores) if errores else "OK: explicaciones.json coincide con NexuZ.bat y el .qmd")
sys.exit(1 if errores else 0)

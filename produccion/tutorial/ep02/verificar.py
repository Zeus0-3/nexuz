r"""Comprueba el episodio 02: que explicaciones.json coincida con los archivos reales y con el .qmd.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep02\verificar.py"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).parent
datos = json.loads((AQUI / "explicaciones.json").read_text(encoding="utf-8"))
qmd = (RAIZ / "libros" / "curso" / "ep02-apis.qmd").read_text(encoding="utf-8")
errores = []
archivos = {}
for b in datos["bloques"]:
    arch = b.get("archivo") or datos["archivo"]
    if arch not in archivos:
        archivos[arch] = (RAIZ / arch).read_text(encoding="utf-8").split("\n")
    lineas = archivos[arch]
    n_pasos = 0
    for p in b["pasos"]:
        n_pasos += 1
        real = lineas[p["linea"] - 1] if p["linea"] <= len(lineas) else None
        if real != p["codigo"]:
            errores.append(f"{arch}:{p['linea']} no coincide: json={p['codigo']!r} real={real!r}")
        if not b["desde"] <= p["linea"] <= b["hasta"]:
            errores.append(f"{arch}:{p['linea']} fuera del bloque {b['desde']}-{b['hasta']}")
        for campo in ("que_hace", "para_que", "resultado"):
            if not p.get(campo):
                errores.append(f"{arch}:{p['linea']} sin {campo}")
        if p["que_hace"] not in qmd:
            errores.append(f"{arch}:{p['linea']} el .qmd no trae la explicación del json")
    # el bloque del qmd debe tener tantas anotaciones como pasos y como lista numerada
    encabezado = f"**{b['titulo']}** (`{arch}`, líneas {b['desde']} a {b['hasta']})"
    i = qmd.find(encabezado)
    if i < 0:
        errores.append(f"falta el encabezado del bloque en el .qmd: {encabezado}")
        continue
    m = re.search(r"```bash\n(.*?)```\n((?:\d+\. [^\n]*\n)+)", qmd[i:], re.S)
    anot = re.findall(r"# <(\d+)>$", m.group(1), re.M)
    lista = re.findall(r"^(\d+)\. ", m.group(2), re.M)
    esperado = [str(k) for k in range(1, n_pasos + 1)]
    if anot != esperado or lista != esperado:
        errores.append(f"anotaciones del bloque «{b['titulo']}» no cuadran: {anot} / {lista}")
# toda línea con contenido de los archivos debe estar explicada
for arch, lineas in archivos.items():
    cubiertas = {p["linea"] for b in datos["bloques"] if (b.get("archivo") or datos["archivo"]) == arch for p in b["pasos"]}
    for k, t in enumerate(lineas, 1):
        if t.strip() and k not in cubiertas:
            errores.append(f"{arch}:{k} sin explicar: {t!r}")
print("\n".join(errores) if errores else "OK: todo coincide")
sys.exit(1 if errores else 0)

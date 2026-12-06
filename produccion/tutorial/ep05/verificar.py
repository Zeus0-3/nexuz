r"""Comprueba que explicaciones.json coincide con el archivo real y que el .qmd es coherente.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep05\verificar.py
"""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).parent
datos = json.loads((AQUI / "explicaciones.json").read_text(encoding="utf-8"))
real = (RAIZ / datos["archivo"]).read_text(encoding="utf-8").split("\n")
errores = []

for b in datos["bloques"]:
    for p in b["pasos"]:
        n = p["linea"]
        if not (b["desde"] <= n <= b["hasta"]):
            errores.append("línea %d fuera del bloque %s" % (n, b["titulo"]))
        if n > len(real) or real[n - 1] != p["codigo"]:
            errores.append("línea %d no coincide: %r" % (n, p["codigo"]))
        for campo in ("que_hace", "para_que", "resultado"):
            if not p.get(campo):
                errores.append("línea %d sin %s" % (n, campo))

# El .qmd: cada # <n> del código debe tener su punto n. y las líneas deben existir en el archivo real
qmd = (RAIZ / "libros" / "curso" / "ep05-tfidf.qmd").read_text(encoding="utf-8")
for i, m in enumerate(re.finditer(r"```python\n(.*?)```\n((?:\d+\.[^\n]*\n?)+)", qmd, re.S), 1):
    codigo, lista = m.group(1).split("\n"), m.group(2)
    marcas = [int(x) for x in re.findall(r"# <(\d+)>\s*$", m.group(1), re.M)]
    puntos = [int(x) for x in re.findall(r"^(\d+)\.", lista, re.M)]
    if marcas != puntos or marcas != list(range(1, len(marcas) + 1)):
        errores.append("bloque %d del qmd: marcas %s vs puntos %s" % (i, marcas, puntos))
    for linea in codigo:
        limpia = re.sub(r"\s*# <\d+>\s*$", "", linea)
        if limpia and limpia not in real:
            errores.append("bloque %d del qmd: línea que no está en el archivo: %r" % (i, limpia))

# La salida del qmd debe ser la de salida.txt
salida = (AQUI / "salida.txt").read_text(encoding="utf-8").strip()
if salida not in qmd:
    errores.append("la salida del qmd no coincide con salida.txt")

print("\n".join(errores) if errores else "Todo coincide.")

r"""Comprueba que explicaciones.json coincide con pasos/paso4_explicar.py y que el .qmd es coherente.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep07\verificar.py
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).resolve().parent
datos = json.loads((AQUI / "explicaciones.json").read_text(encoding="utf-8"))
lineas = (RAIZ / datos["archivo"]).read_text(encoding="utf-8").split("\n")
errores = []

pasos = []
for b in datos["bloques"]:
    for p in b["pasos"]:
        pasos.append(p)
        if not b["desde"] <= p["linea"] <= b["hasta"]:
            errores.append("línea %d fuera del bloque %s" % (p["linea"], b["titulo"]))
        if lineas[p["linea"] - 1] != p["codigo"]:
            errores.append("línea %d: el código no coincide" % p["linea"])
        for campo in ("que_hace", "para_que", "resultado"):
            if not p.get(campo):
                errores.append("línea %d: falta %s" % (p["linea"], campo))

# Toda línea no vacía debe estar explicada
explicadas = {p["linea"] for p in pasos}
for n, t in enumerate(lineas, 1):
    if t.strip() and n not in explicadas:
        errores.append("línea %d sin explicar" % n)

# El .qmd: cada # <n> del código tiene su punto n. y el código coincide línea por línea
qmd = (RAIZ / "libros" / "curso" / "ep07-por-que.qmd").read_text(encoding="utf-8")
bloque = re.search(r"```python\n(.*?)```", qmd, re.S).group(1).split("\n")
codigo_qmd = [re.sub(r"  # <\d+>$", "", l) for l in bloque]
if [l for l in codigo_qmd if l.strip()] != [l for l in lineas if l.strip()]:
    errores.append("el código del .qmd difiere del archivo real")
marcas = [int(m) for l in bloque for m in re.findall(r"# <(\d+)>$", l)]
puntos = [int(m) for m in re.findall(r"^(\d+)\. \*\*Línea", qmd, re.M)]
if marcas != list(range(1, len(marcas) + 1)) or marcas != puntos:
    errores.append("anotaciones del .qmd no coinciden con la lista numerada")
if len(marcas) != len(pasos):
    errores.append("el .qmd tiene %d anotaciones y el JSON %d pasos" % (len(marcas), len(pasos)))

print("pasos:", len(pasos), "| anotaciones .qmd:", len(marcas))
print("\n".join(errores) if errores else "TODO BIEN")
sys.exit(1 if errores else 0)

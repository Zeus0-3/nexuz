"""Episodio 13. Comprueba explicaciones.json contra web/index.html y las anotaciones del .qmd.

Uso (desde la raíz del proyecto): .venv\\Scripts\\python.exe produccion\\tutorial\\ep13\\verificar.py
"""
import json
import re
import sys
from pathlib import Path

aqui = Path(__file__).parent
raiz = aqui.parents[2]
datos = json.loads((aqui / "explicaciones.json").read_text(encoding="utf-8"))
lineas = (raiz / datos["archivo"]).read_text(encoding="utf-8").splitlines()
errores = 0
vistas = set()

# 1. Cada "linea"/"codigo" coincide con el archivo real
for b in datos["bloques"]:
    if not (1 <= b["desde"] <= b["hasta"] <= len(lineas)):
        print("rango fuera:", b["titulo"]); errores += 1
    for p in b["pasos"]:
        n = p["linea"]
        if n in vistas:
            print("linea repetida:", n); errores += 1
        vistas.add(n)
        if not (b["desde"] <= n <= b["hasta"]):
            print(f"linea {n} fuera del bloque {b['titulo']}"); errores += 1
        if lineas[n - 1].strip() != p["codigo"].strip():
            print(f"linea {n} NO coincide:\n  json: {p['codigo']!r}\n  real: {lineas[n-1]!r}"); errores += 1
        for k in ("que_hace", "para_que", "resultado"):
            if not p.get(k):
                print(f"linea {n}: falta {k}"); errores += 1

# 2. En el .qmd cada marca <n> del código tiene su punto n. en la lista de abajo
qmd = (raiz / "libros" / "curso" / "ep13-html.qmd").read_text(encoding="utf-8")
patron = r"```html\n(.*?)```\n((?:\d+\. [^\n]*\n)+)"
bloques = list(re.finditer(patron, qmd, re.S))
for i, m in enumerate(bloques, 1):
    marcas = [int(x) for x in re.findall(r"<!-- <(\d+)> -->", m.group(1))]
    puntos = [int(x) for x in re.findall(r"^(\d+)\. ", m.group(2), re.M)]
    if marcas != puntos or puntos != list(range(1, len(puntos) + 1)):
        print(f"bloque qmd {i}: marcas {marcas} vs puntos {puntos}"); errores += 1

print(f"pasos del json: {len(vistas)}, bloques del qmd: {len(bloques)}, errores: {errores}")
sys.exit(1 if errores else 0)

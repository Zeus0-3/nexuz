"""Verifica explicaciones.json del episodio 12 contra los archivos reales y las anotaciones del .qmd.
Correr desde la raíz del repo: .venv/Scripts/python.exe produccion/tutorial/ep12/verificar.py
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
CARPETA = Path(__file__).resolve().parent
QMD = RAIZ / "libros" / "curso" / "ep12-backend.qmd"
exp = json.loads((CARPETA / "explicaciones.json").read_text(encoding="utf-8"))
errores = []
total = 0
for b in exp["bloques"]:
    ruta = RAIZ / b.get("archivo", exp["archivo"])
    lineas = ruta.read_text(encoding="utf-8").split("\n")
    if not (1 <= b["desde"] <= b["hasta"] <= len(lineas)):
        errores.append(f"bloque «{b['titulo']}»: rango {b['desde']}-{b['hasta']} fuera del archivo")
    for p in b["pasos"]:
        total += 1
        n = p["linea"]
        if not (b["desde"] <= n <= b["hasta"]):
            errores.append(f"{ruta.name}:{n} fuera del rango del bloque")
        real = lineas[n - 1].rstrip("\r") if n <= len(lineas) else None
        if real != p["codigo"]:
            errores.append(f"{ruta.name}:{n} no coincide\n  json: {p['codigo']!r}\n  real: {real!r}")
        for k in ("que_hace", "para_que", "resultado"):
            if not p.get(k):
                errores.append(f"{ruta.name}:{n} sin «{k}»")

# El .qmd: cada # <n> del código tiene su punto n. y el texto coincide con el json
texto = QMD.read_text(encoding="utf-8")
bloques_qmd = re.findall(r"```(?:python|bash)\n(.*?)```\n(.*?)(?=\n###|\n## |\Z)", texto, re.S)
if len(bloques_qmd) != len(exp["bloques"]):
    errores.append(f"qmd tiene {len(bloques_qmd)} bloques de código y el json {len(exp['bloques'])}")
for (codigo, resto), b in zip(bloques_qmd, exp["bloques"]):
    marcas = [int(m) for m in re.findall(r"# <(\d+)>\s*$", codigo, re.M)]
    puntos = [int(m) for m in re.findall(r"^(\d+)\. ", resto, re.M)]
    if marcas != list(range(1, len(b["pasos"]) + 1)) or puntos != marcas:
        errores.append(f"qmd «{b['titulo']}»: marcas {marcas} vs puntos {puntos} vs {len(b['pasos'])} pasos")
        continue
    for p, punto in zip(b["pasos"], re.findall(r"^\d+\. (.*)$", resto, re.M)):
        esperado = f"{p['que_hace']} *Para qué:* {p['para_que']} *Resultado:* {p['resultado']}"
        if punto != esperado:
            errores.append(f"qmd «{b['titulo']}» punto de la línea {p['linea']} difiere del json")

# salida.txt incluida tal cual en el .qmd
salida = (CARPETA / "salida.txt").read_text(encoding="utf-8").strip()
if salida not in texto:
    errores.append("la salida de salida.txt no aparece completa en el .qmd")

print(f"{total} pasos revisados.")
if errores:
    print("\n".join(errores))
    sys.exit(1)
print("Todo coincide.")

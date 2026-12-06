r"""Comprueba el episodio 04: (1) cada "linea"/"codigo" de explicaciones.json coincide con el archivo real,
(2) el demo corre y su salida coincide con salida.txt (salvo la hora de la bitácora temporal),
(3) cada # <n> del .qmd tiene su punto n. y viceversa.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep04\verificar.py"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).parent
datos = json.loads((AQUI / "explicaciones.json").read_text(encoding="utf-8"))
fallos = total = 0
for bloque in datos["bloques"]:
    arch = bloque.get("archivo", datos["archivo"])
    lineas = (RAIZ / arch).read_text(encoding="utf-8").split("\n")
    for p in bloque["pasos"]:
        total += 1
        real = lineas[p["linea"] - 1] if p["linea"] <= len(lineas) else None
        if real is None or real.strip() != p["codigo"].strip():
            fallos += 1
            print(f"FALLA {arch}:{p['linea']}\n  json: {p['codigo']!r}\n  real: {real!r}")
        if not bloque["desde"] <= p["linea"] <= bloque["hasta"]:
            print(f"AVISO línea {p['linea']} fuera del rango del bloque «{bloque['titulo']}»")
print(f"{total} pasos revisados, {fallos} fallas")

# demo: misma salida que salida.txt (la hora de la bitácora cambia en cada corrida)
env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
sal = subprocess.run([sys.executable, str(AQUI / "demo.py")], capture_output=True, text=True, encoding="utf-8", env=env, cwd=RAIZ)
hora = lambda t: re.sub(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d", "HORA", t).replace("\r\n", "\n").strip()
if sal.returncode or hora(sal.stdout) != hora((AQUI / "salida.txt").read_text(encoding="utf-8")):
    fallos += 1
    print("FALLA demo.py: error o salida distinta de salida.txt\n", sal.stderr[-500:])
else:
    print("demo.py corre y coincide con salida.txt")

# qmd: anotaciones
qmd = (RAIZ / "libros" / "curso" / "ep04-cache-fuentes.qmd").read_text(encoding="utf-8")
for m in re.finditer(r"```python\n(.*?)```\n((?:\d+\. [^\n]*\n?)+)", qmd, re.S):
    en_codigo = [int(n) for n in re.findall(r"# <(\d+)>", m.group(1))]
    en_lista = [int(n) for n in re.findall(r"^(\d+)\. ", m.group(2), re.M)]
    if en_codigo != en_lista or en_codigo != list(range(1, len(en_codigo) + 1)):
        fallos += 1
        print("FALLA anotaciones:", m.group(1)[:50].strip(), en_codigo, en_lista)
print("anotaciones del qmd revisadas")
raise SystemExit(1 if fallos else 0)

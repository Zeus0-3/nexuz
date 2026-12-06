r"""Verifica el episodio 06: líneas de explicaciones.json contra pasos/paso3_agrupar.py
y anotaciones (# <n>) del .qmd contra su lista numerada.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep06\verificar.py
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
ep = Path(__file__).resolve().parent
datos = json.loads((ep / "explicaciones.json").read_text(encoding="utf-8"))
codigo = (RAIZ / datos["archivo"]).read_text(encoding="utf-8").splitlines()
errores = []

vistas = set()
for b in datos["bloques"]:
    for p in b["pasos"]:
        n = p["linea"]
        vistas.add(n)
        if not b["desde"] <= n <= b["hasta"]:
            errores.append("línea %d fuera del bloque %s" % (n, b["titulo"]))
        if n > len(codigo) or codigo[n - 1] != p["codigo"]:
            errores.append("línea %d no coincide: %r" % (n, p["codigo"]))
        for campo in ("que_hace", "para_que", "resultado"):
            if not p.get(campo, "").strip():
                errores.append("línea %d sin %s" % (n, campo))
no_vacias = {i + 1 for i, t in enumerate(codigo) if t.strip()}
if no_vacias - vistas:
    errores.append("líneas sin explicar: %s" % sorted(no_vacias - vistas))

# .qmd: cada bloque python con # <n> tiene su lista 1..n debajo
qmd = (RAIZ / "libros" / "curso" / "ep06-kmeans.qmd").read_text(encoding="utf-8")
for m in re.finditer(r"```python\n(.*?)```\n((?:\d+\. [^\n]*\n)+)", qmd, re.S):
    ancla = [int(x) for x in re.findall(r"# <(\d+)>\s*$", m.group(1), re.M)]
    lista = [int(x) for x in re.findall(r"^(\d+)\. ", m.group(2), re.M)]
    if ancla != lista:
        errores.append("anotaciones %s != lista %s" % (ancla, lista))

print("\n".join(errores) if errores else "TODO BIEN: %d líneas verificadas" % len(vistas))
sys.exit(1 if errores else 0)

r"""Comprueba explicaciones.json del ep10 contra los archivos reales y las anotaciones del .qmd.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep10\verificar.py
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).parent
d = json.loads((AQUI / "explicaciones.json").read_text(encoding="utf-8"))
errores = []
n_pasos = 0
for b in d["bloques"]:
    lineas = (RAIZ / b["archivo"]).read_text(encoding="utf-8").split("\n")
    for p in b["pasos"]:
        n_pasos += 1
        real = lineas[p["linea"] - 1] if 0 < p["linea"] <= len(lineas) else None
        if real != p["codigo"]:
            errores.append("%s:%s json=%r real=%r" % (b["archivo"], p["linea"], p["codigo"], real))
        if not b["desde"] <= p["linea"] <= b["hasta"]:
            errores.append("línea %s fuera del bloque %r" % (p["linea"], b["titulo"]))
        for campo in ("que_hace", "para_que", "resultado"):
            if not p.get(campo, "").strip():
                errores.append("línea %s sin %s" % (p["linea"], campo))

# .qmd: cada # <n> del código debe tener su punto n. en la lista siguiente
qmd = (RAIZ / "libros" / "curso" / "ep10-grafo-mmr.qmd").read_text(encoding="utf-8").split("\n")
i = 0
bloques_qmd = 0
while i < len(qmd):
    if qmd[i].startswith("```python"):
        bloques_qmd += 1
        j = i + 1
        marcas = []
        while not qmd[j].startswith("```"):
            marcas += [int(m) for m in re.findall(r"# <(\d+)>\s*$", qmd[j])]
            j += 1
        k = j + 1
        puntos = []
        while k < len(qmd) and (re.match(r"^\d+\. ", qmd[k]) or qmd[k] == ""):
            m = re.match(r"^(\d+)\. ", qmd[k])
            if m:
                puntos.append(int(m.group(1)))
            k += 1
        if marcas != puntos or marcas != list(range(1, len(marcas) + 1)):
            errores.append("qmd bloque %d (línea %d): marcas %s, puntos %s" % (bloques_qmd, i + 1, marcas, puntos))
        i = k
    else:
        i += 1

print("pasos revisados:", n_pasos, "| bloques de código en el qmd:", bloques_qmd)
print("\n".join(errores) if errores else "TODO COINCIDE")
sys.exit(1 if errores else 0)

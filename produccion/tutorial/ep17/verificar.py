"""Verifica el episodio 17: (1) cada "linea"/"codigo" de explicaciones.json coincide con el archivo real;
(2) el .qmd tiene el código exacto, la numeración de anotaciones de Quarto y los textos del JSON.
Correr desde la raíz: python produccion/tutorial/ep17/verificar.py"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
d = json.loads((Path(__file__).parent / "explicaciones.json").read_text(encoding="utf-8"))
errores = 0


def mal(*msg):
    global errores
    errores += 1
    print(*msg)


for b in d["bloques"]:
    arch = b.get("archivo", d["archivo"])
    lineas = (RAIZ / arch).read_text(encoding="utf-8").split("\n")
    for p in b["pasos"]:
        n = p["linea"]
        real = lineas[n - 1] if 1 <= n <= len(lineas) else None
        if real is None or real.rstrip() != p["codigo"].rstrip():
            mal(f"MAL {arch}:{n}\n  json: {p['codigo']!r}\n  real: {real!r}")
        if not (b["desde"] <= n <= b["hasta"]):
            mal(f"FUERA DE BLOQUE {arch}:{n} ({b['desde']}-{b['hasta']})")
        for campo in ("que_hace", "para_que", "resultado"):
            if not p.get(campo):
                mal(f"VACÍO {campo} en {arch}:{n}")
        if "�" in json.dumps(p, ensure_ascii=False):
            mal(f"CARÁCTER ROTO en {arch}:{n}")
    if "�" in b["titulo"]:
        mal("CARÁCTER ROTO en título:", b["titulo"])

# ---- Parte 2: el .qmd contra el archivo real y el JSON ----
qmd = (RAIZ / "libros" / "curso" / "ep17-evaluar.qmd").read_text(encoding="utf-8")
patron = re.compile(r"```python\n((?s:.*?))```\n((?:\d+\. [^\n]*\n)+)")
bloques_qmd = patron.findall(qmd)
if len(bloques_qmd) != len(d["bloques"]):
    mal("bloques en .qmd:", len(bloques_qmd), "bloques en JSON:", len(d["bloques"]))
for (codigo, lista), b in zip(bloques_qmd, d["bloques"]):
    arch = b.get("archivo", d["archivo"])
    reales = (RAIZ / arch).read_text(encoding="utf-8").split("\n")[b["desde"] - 1:b["hasta"]]
    anotadas = []
    for linea in codigo.rstrip("\n").split("\n"):
        m = re.search(r"  # <(\d+)>$", linea)
        anotadas.append((linea[:m.start()] if m else linea, int(m.group(1)) if m else None))
    if [a for a, _ in anotadas] != [r.rstrip() for r in reales]:
        mal("CÓDIGO DEL .qmd DIFIERE del archivo real:", arch, b["desde"], b["hasta"])
    numeros = [n for _, n in anotadas if n]
    items = re.findall(r"^(\d+)\. \*\*Línea (\d+)\*\*: (.*)$", lista, re.M)
    if numeros != list(range(1, len(numeros) + 1)) or [int(i[0]) for i in items] != numeros:
        mal("NUMERACIÓN: anotaciones", numeros, "vs lista", [i[0] for i in items], arch, b["desde"])
    if len(items) != len(b["pasos"]):
        mal("PASOS distintos de ítems:", arch, b["desde"], len(items), len(b["pasos"]))
    for (n, lin, texto), p in zip(items, b["pasos"]):
        texto = texto.replace("`", "")   # el .qmd pone código entre comillas invertidas
        if int(lin) != p["linea"]:
            mal("LÍNEA del ítem", n, "es", lin, "y en el JSON", p["linea"], arch)
        if p["que_hace"] not in texto or p["para_que"] not in texto or p["resultado"] not in texto:
            mal("TEXTO del ítem distinto al JSON:", arch, lin)
    con_nota = [b["desde"] + i for i, (_, n) in enumerate(anotadas) if n]
    if con_nota != [p["linea"] for p in b["pasos"]]:
        mal("LA LÍNEA ANOTADA no coincide con la del paso:", arch, b["desde"])
print("errores:", errores)
sys.exit(1 if errores else 0)

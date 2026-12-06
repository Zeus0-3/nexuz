"""Verifica que cada «linea»/«codigo» de explicaciones.json coincida con web/estilo.css.
Uso (desde la raíz): python produccion/tutorial/ep14/verificar.py"""
import json
from pathlib import Path

carpeta = Path(__file__).parent
datos = json.loads((carpeta / "explicaciones.json").read_text(encoding="utf-8"))
lineas = Path(datos["archivo"]).read_text(encoding="utf-8").splitlines()
malas, total = 0, 0
for bloque in datos["bloques"]:
    for p in bloque["pasos"]:
        total += 1
        n = p["linea"]
        real = lineas[n - 1] if 1 <= n <= len(lineas) else None
        if real != p["codigo"]:
            malas += 1
            print(f"MAL línea {n}:\n  json: {p['codigo']!r}\n  real: {real!r}")
        if not (bloque["desde"] <= n <= bloque["hasta"]):
            malas += 1
            print(f"Línea {n} fuera del bloque {bloque['desde']}-{bloque['hasta']}")
print(f"{total} pasos revisados, {malas} problemas")

# --- Comprobación del .qmd: código, anotaciones y texto contra explicaciones.json ---
import re
qmd = (carpeta.parents[2] / "libros" / "curso" / "ep14-css.qmd").read_text(encoding="utf-8")
bloques_qmd = re.findall(r"```css\n([^`]*)```\n\n((?:\d+\. .*\n)+)", qmd)
malas = 0
if len(bloques_qmd) != len(datos["bloques"]):
    malas += 1
    print(f"QMD: {len(bloques_qmd)} bloques css, JSON {len(datos['bloques'])}")
for (codigo, lista), b in zip(bloques_qmd, datos["bloques"]):
    marcas = re.findall(r"  /\* <(\d+)> \*/$", codigo, re.M)
    items = re.findall(r"^(\d+)\. (.*)$", lista, re.M)
    if marcas != [str(i) for i in range(1, len(b["pasos"]) + 1)] or len(items) != len(b["pasos"]):
        malas += 1
        print(f"QMD «{b['titulo']}»: marcas={len(marcas)} puntos={len(items)} pasos={len(b['pasos'])}")
    for linea_q, p in zip(codigo.splitlines(), b["pasos"]):
        if re.sub(r"  /\* <\d+> \*/$", "", linea_q) != p["codigo"]:
            malas += 1
            print(f"QMD línea {p['linea']} difiere del código real")
    for (n, txt), p in zip(items, b["pasos"]):
        esperado = f"**Qué hace:** {p['que_hace']} **Para qué:** {p['para_que']} **Resultado:** {p['resultado']}"
        if txt != esperado:
            malas += 1
            print(f"QMD línea {p['linea']}: texto distinto de explicaciones.json")
print(f"QMD: {malas} problemas")

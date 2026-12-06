"""Comprueba que cada "linea"/"codigo" de explicaciones.json coincide con web/app.js. Uso (desde la raíz): python produccion/tutorial/ep15/verificar.py"""
import json
from pathlib import Path

carpeta = Path(__file__).parent
datos = json.loads((carpeta / "explicaciones.json").read_text(encoding="utf-8"))
real = Path(datos["archivo"]).read_text(encoding="utf-8").splitlines()
malos = 0
for b in datos["bloques"]:
    if not (1 <= b["desde"] <= b["hasta"] <= len(real)):
        print("Rango fuera del archivo:", b["titulo"]); malos += 1
    for p in b["pasos"]:
        n = p["linea"]
        if not (b["desde"] <= n <= b["hasta"]):
            print(f"línea {n} fuera del bloque «{b['titulo']}» ({b['desde']}-{b['hasta']})"); malos += 1
        if n > len(real) or real[n - 1] != p["codigo"]:
            print(f"línea {n} no coincide:\n  json: {p['codigo']!r}\n  real: {real[n-1] if n <= len(real) else None!r}"); malos += 1
        for k in ("que_hace", "para_que", "resultado"):
            if not p.get(k):
                print(f"línea {n}: falta {k}"); malos += 1

# Segunda parte: el .qmd debe tener cada «// <n>» con su punto n. y decir lo mismo que el JSON
import re
qmd = (carpeta.parents[2] / "libros/curso/ep15-javascript.qmd").read_text(encoding="utf-8")
partes = re.findall(r"```javascript\n(.*?)```\n\n((?:\d+\. [^\n]*\n)+)", qmd, re.S)
if len(partes) != len(datos["bloques"]):
    print("bloques en el .qmd:", len(partes), "| en el JSON:", len(datos["bloques"])); malos += 1
for (codigo, lista), b in zip(partes, datos["bloques"]):
    marcas = [int(m) for m in re.findall(r"// <(\d+)>$", codigo, re.M)]
    puntos = re.findall(r"^(\d+)\. \*\*Línea (\d+)\.\*\* (.*)$", lista, re.M)
    if marcas != list(range(1, len(marcas) + 1)) or [int(n) for n, _, _ in puntos] != marcas or len(marcas) != len(b["pasos"]):
        print(f"«{b['titulo']}»: marcas {len(marcas)}, puntos {len(puntos)}, pasos {len(b['pasos'])}"); malos += 1
        continue
    for (n, lin, texto), p in zip(puntos, b["pasos"]):
        esperado = f"{p['que_hace']} *Para qué:* {p['para_que']} *Resultado:* {p['resultado']}"
        if int(lin) != p["linea"] or texto.strip() != esperado.strip():
            print(f"«{b['titulo']}» punto {n} (línea {lin}) difiere del JSON"); malos += 1
print("OK: todo coincide" if not malos else f"{malos} problemas")
raise SystemExit(1 if malos else 0)

"""Comprueba que cada "linea"/"codigo" de explicaciones.json coincide con v3/exportar.py y que el .qmd tiene un punto por anotación. Uso (desde la raíz): python produccion/tutorial/ep16/verificar.py"""
import json
import re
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

# .qmd: bloque de código anotado vs. lista numerada vs. json
qmd = (carpeta.parents[2] / "libros/curso/ep16-exportar.qmd").read_text(encoding="utf-8")
codigo = re.search(r"```python\n(.*?)```", qmd, re.S).group(1).splitlines()
pasos = [p for b in datos["bloques"] for p in b["pasos"]]
anot = [(int(m.group(1)), l) for l in codigo if (m := re.search(r"  # <(\d+)>$", l))]
if [a for a, _ in anot] != list(range(1, len(pasos) + 1)):
    print("anotaciones del .qmd no son 1..n consecutivas"); malos += 1
for (a, l), p in zip(anot, pasos):
    if re.sub(r"  # <\d+>$", "", l) != p["codigo"]:
        print(f"anotación {a} no coincide con la línea {p['linea']}"); malos += 1
lista = re.findall(r"^(\d+)\. \*\*Línea (\d+)\.\*\*", qmd, re.M)
if [(int(a), int(b)) for a, b in lista] != [(i + 1, p["linea"]) for i, p in enumerate(pasos)]:
    print("la lista numerada del .qmd no corresponde a las anotaciones/json"); malos += 1
salida = (carpeta / "salida.txt").read_text(encoding="utf-8").strip()
if salida not in qmd:
    print("la salida del .qmd difiere de salida.txt"); malos += 1
print("OK: todo coincide" if not malos else f"{malos} problemas")
raise SystemExit(1 if malos else 0)

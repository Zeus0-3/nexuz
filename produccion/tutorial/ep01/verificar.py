r"""Verifica explicaciones.json del ep01 contra los archivos reales y el .qmd.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep01\verificar.py"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
QMD = RAIZ / "libros" / "curso" / "ep01-herramientas.qmd"
datos = json.loads((Path(__file__).parent / "explicaciones.json").read_text(encoding="utf-8"))
errores = []

for b in datos["bloques"]:
    lineas = (RAIZ / b["archivo"]).read_text(encoding="utf-8").splitlines()
    for p in b["pasos"]:
        if p["linea"] > len(lineas) or lineas[p["linea"] - 1] != p["codigo"]:
            errores.append(f'{b["archivo"]}:{p["linea"]} no coincide con {p["codigo"]!r}')
    if not (b["desde"] == 1 and b["hasta"] == len(lineas)):
        errores.append(f'{b["archivo"]}: rango {b["desde"]}-{b["hasta"]} vs {len(lineas)} líneas')
    if [p["linea"] for p in b["pasos"]] != list(range(1, len(lineas) + 1)):
        errores.append(f'{b["archivo"]}: faltan líneas por explicar')

# anotaciones del .qmd: cada "# <n>" tiene su "n." debajo, en orden
texto = QMD.read_text(encoding="utf-8")
for bloque in re.findall(r"```\w+\n((?:(?!```).)*?)```\n((?:\d+\. [^\n]*\n?)+)", texto, re.S):
    marcas = re.findall(r"# <(\d+)>", bloque[0])
    puntos = re.findall(r"^(\d+)\. ", bloque[1], re.M)
    if marcas != puntos:
        errores.append(f"qmd: marcas {marcas} vs puntos {puntos}")

print("\n".join(errores) if errores else "Todo coincide.")
sys.exit(1 if errores else 0)

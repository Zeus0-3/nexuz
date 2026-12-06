r"""Comprueba que cada "linea"/"codigo" de explicaciones.json coincide con el archivo real.
Correr desde la raíz del repo: .venvScripts\python.exe produccion\tutorial\ep08\verificar.py"""
import json
from pathlib import Path

aqui = Path(__file__).resolve().parent
raiz = aqui.parents[2]
datos = json.loads((aqui / "explicaciones.json").read_text(encoding="utf-8"))
errores = 0
for b in datos["bloques"]:
    lineas = (raiz / b.get("archivo", datos["archivo"])).read_text(encoding="utf-8").split("\n")
    for p in b["pasos"]:
        real = lineas[p["linea"] - 1]
        if real != p["codigo"]:
            errores += 1
            print("DIFIERE línea", p["linea"], "\n  json:", repr(p["codigo"]), "\n  real:", repr(real))
        if not b["desde"] <= p["linea"] <= b["hasta"]:
            errores += 1
            print("fuera del bloque:", p["linea"])
print("pasos:", sum(len(b["pasos"]) for b in datos["bloques"]), "| errores:", errores)

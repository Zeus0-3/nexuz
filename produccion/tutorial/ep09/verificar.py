"""Comprueba que cada linea/codigo de explicaciones.json coincide con el archivo real."""
import json
from pathlib import Path

aqui = Path(__file__).resolve().parent
raiz = aqui.parents[2]
datos = json.loads((aqui / "explicaciones.json").read_text(encoding="utf-8"))
lineas = (raiz / datos["archivo"]).read_text(encoding="utf-8").split("\n")
errores = 0
for b in datos["bloques"]:
    if not (1 <= b["desde"] <= b["hasta"] <= len(lineas)):
        print("rango fuera de archivo:", b["titulo"]); errores += 1
    for p in b["pasos"]:
        n = p["linea"]
        if not (b["desde"] <= n <= b["hasta"]):
            print(f"linea {n} fuera del bloque {b['titulo']!r}"); errores += 1
        if lineas[n - 1] != p["codigo"]:
            print(f"linea {n} NO coincide:\n  json: {p['codigo']!r}\n  real: {lineas[n-1]!r}"); errores += 1
print("OK" if not errores else f"{errores} errores")
raise SystemExit(1 if errores else 0)

r"""Comprueba que cada "linea"/"codigo" de explicaciones.json coincide con el archivo real.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep03\verificar.py"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
datos = json.loads((Path(__file__).parent / "explicaciones.json").read_text(encoding="utf-8"))
archivos = [datos["archivo"]] + [a for a in (datos.get("archivos_extra") or [])]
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
raise SystemExit(1 if fallos else 0)

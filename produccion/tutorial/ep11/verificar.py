r"""Comprueba explicaciones.json del episodio 11 contra el código real (línea y texto exactos).
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep11\verificar.py"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
datos = json.loads((AQUI / "explicaciones.json").read_text(encoding="utf-8"))
fallas, total = 0, 0
archivos = datos["archivo"] if isinstance(datos["archivo"], list) else [datos["archivo"]]
for b in datos["bloques"]:
    ruta = RAIZ / b.get("archivo", archivos[0])
    lineas = ruta.read_text(encoding="utf-8").split("\n")
    for p in b["pasos"]:
        total += 1
        real = lineas[p["linea"] - 1] if 0 < p["linea"] <= len(lineas) else None
        if real != p["codigo"]:
            fallas += 1
            print(f"FALLA {ruta.name}:{p['linea']}\n  json: {p['codigo']!r}\n  real: {real!r}")
        if not (b["desde"] <= p["linea"] <= b["hasta"]):
            fallas += 1
            print(f"FUERA DE BLOQUE {ruta.name}:{p['linea']} ({b['titulo']})")
        for k in ("que_hace", "para_que", "resultado"):
            if not p.get(k):
                print(f"AVISO: falta {k} en {ruta.name}:{p['linea']}")
print(f"{total} pasos revisados, {fallas} fallas")
sys.exit(1 if fallas else 0)

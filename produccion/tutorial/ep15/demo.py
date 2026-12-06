"""Episodio 15. Lee web/app.js (sin ejecutarlo) y las respuestas ya calculadas de web/demo/ que usa el modo demo."""
import json
import re
from pathlib import Path

js = Path("web/app.js").read_text(encoding="utf-8")
lineas = js.splitlines()
print(f"Archivo: web/app.js ({len(lineas)} líneas)")

print("\nFunciones declaradas:")
for n, l in enumerate(lineas, 1):
    m = re.match(r"(async )?function (\w+)\(([^)]*)\)", l)
    if m:
        print(f"  línea {n:>3}: {'async ' if m[1] else ''}{m[2]}({m[3]})")

print("\nPantallas e ids que toca con $(\"...\"):")
ids = sorted(set(re.findall(r'\$\("(\w+)"\)', js)))
print("  " + ", ".join(ids))

print("\nRutas que pide al servidor con pedir(...):")
print("  " + ", ".join(sorted(set(re.findall(r'pedir\("(/\w+)"', js)))))

# Lo que haría el modo demo: leer archivos en vez de preguntar al servidor
sesiones = json.loads(Path("web/demo/sesiones.json").read_text(encoding="utf-8"))
print(f"\nweb/demo/sesiones.json: {len(sesiones)} sesiones")
for s in sesiones:
    print(f"  {s['id']} · {s['modo']}")

carpeta = Path("web/demo") / sesiones[0]["id"]
print(f"\nArchivos de la primera sesión ({carpeta}):")
for a in sorted(carpeta.glob("*.json")):
    print(f"  {a.name} ({a.stat().st_size} bytes)")

enfoque = json.loads((carpeta / "enfoque.json").read_text(encoding="utf-8"))
print("\nenfoque.json -> lo que pinta pintarEnfoque:")
print("  claves:", ", ".join(enfoque))
print("  pregunta de enfoque:", enfoque["pregunta"]["pregunta"])
print("  opciones:", len(enfoque["opciones"]) if "opciones" in enfoque else len(enfoque["pregunta"]["opciones"]))
print("  puntos del mapa:", len(enfoque["puntos"]), "| primer punto [x, y, grupo]:", enfoque["puntos"][0])

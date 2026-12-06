"""Episodio 14. Lee web/estilo.css y cuenta sus piezas: variables, fuentes, animaciones, flex/grid (no usa red ni caché)."""
import re
from pathlib import Path

ARCHIVO = Path("web/estilo.css")
texto = ARCHIVO.read_text(encoding="utf-8")
sin_comentarios = re.sub(r"/\*.*?\*/", "", texto, flags=re.S)

print(f"Archivo: {ARCHIVO} ({len(texto.splitlines())} líneas)")

# 1) Variables de :root
raiz = re.search(r":root\s*\{(.*?)\}", sin_comentarios, re.S).group(1)
variables = re.findall(r"(--[\w-]+):\s*([^;]+);", raiz)
print(f"\nVariables en :root: {len(variables)}")
for nombre, valor in variables:
    usos = sin_comentarios.count(f"var({nombre})")
    print(f"  {nombre:<10} = {valor.strip()[:44]:<44} usada {usos} veces")

# 2) Fuentes locales: ¿existe cada archivo?
print("\nFuentes locales (@font-face):")
for archivo in re.findall(r"url\((fuentes/[^)]+)\)", sin_comentarios):
    ruta = ARCHIVO.parent / archivo
    estado = f"{ruta.stat().st_size // 1024} KB" if ruta.exists() else "NO existe"
    print(f"  {archivo:<42} {estado}")

# 3) Animaciones y transiciones
print("\nAnimaciones (@keyframes):", ", ".join(re.findall(r"@keyframes\s+(\w+)", sin_comentarios)))
print("Reglas con transition:")
for sel, cuerpo in re.findall(r"([^{}]+)\{([^{}]*)\}", sin_comentarios):
    m = re.search(r"transition:\s*([^;]+);", cuerpo)
    if m:
        print(f"  {' '.join(sel.split()):<14} -> {m.group(1).strip()}")

# 4) Flex y grid
for clave in ("display: flex", "display: grid"):
    print(f"\nVeces que aparece «{clave}»: {sin_comentarios.count(clave)}")

# 5) Cambiar el look en un solo lugar (solo en memoria, el archivo no se toca)
nuevo = texto.replace("--acento: #a78bfa;", "--acento: #ff8a3d;")
print(f"\nSi cambiara --acento a naranja, el color nuevo se aplicaría en "
      f"{nuevo.count('var(--acento)')} sitios sin tocar ninguna otra línea.")

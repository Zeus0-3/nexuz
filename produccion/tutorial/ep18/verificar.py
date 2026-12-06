r"""Episodio 18. Comprueba explicaciones.json y el .qmd contra los archivos reales.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep18\verificar.py
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path.cwd()
CARPETA = RAIZ / "produccion" / "tutorial" / "ep18"
QMD = RAIZ / "libros" / "curso" / "ep18-publicar.qmd"
# archivo de cada bloque, en el orden de explicaciones.json
ARCHIVOS = [".gitignore"] * 4 + ["NOTICE.md"] * 4 + ["LICENSE"]
errores = []


def leer(nombre):
    return (RAIZ / nombre).read_text(encoding="utf-8").split("\n")


datos = json.loads((CARPETA / "explicaciones.json").read_text(encoding="utf-8"))
if len(datos["bloques"]) != len(ARCHIVOS):
    errores.append(f"se esperaban {len(ARCHIVOS)} bloques y hay {len(datos['bloques'])}")

# 1. cada "linea"/"codigo" coincide con el archivo real
pasos_por_bloque = []
for b, nombre in zip(datos["bloques"], ARCHIVOS):
    real = leer(nombre)
    lineas = [p["linea"] for p in b["pasos"]]
    pasos_por_bloque.append(lineas)
    for p in b["pasos"]:
        n = p["linea"]
        if not b["desde"] <= n <= b["hasta"]:
            errores.append(f"{nombre}:{n} fuera del bloque {b['desde']}-{b['hasta']}")
        if n > len(real) or real[n - 1] != p["codigo"]:
            errores.append(f"{nombre}:{n} no coincide: {p['codigo']!r} vs {real[n - 1:n]!r}")
        for campo in ("que_hace", "para_que", "resultado"):
            if not p.get(campo):
                errores.append(f"{nombre}:{n} sin {campo}")
    if lineas != sorted(set(lineas)) or lineas[-1] != b["hasta"]:
        errores.append(f"{b['titulo']}: los pasos deben ir en orden y terminar en la línea {b['hasta']}")

# 2. el .qmd: bloques de código, anotaciones y lista numerada
texto = QMD.read_text(encoding="utf-8")


def bloques_qmd(texto):
    """Devuelve (lenguaje, código, lista numerada) de cada bloque con lenguaje."""
    res, lineas, i = [], texto.split("\n"), 0
    while i < len(lineas):
        m = re.match(r"```(\w*)$", lineas[i])
        if not m:
            i += 1
            continue
        j = i + 1
        while lineas[j] != "```":
            j += 1
        lista, k = [], j + 1
        while k < len(lineas) and re.match(r"\d+\. ", lineas[k]):
            lista.append(lineas[k])
            k += 1
        if m.group(1):
            res.append((m.group(1), "\n".join(lineas[i + 1:j]), "\n".join(lista)))
        i = j + 1
    return res


bloques = bloques_qmd(texto)
archivo_qmd = [b for b in bloques if b[0] in ("bash", "markdown") and "<" in b[1] and "git remote" not in b[1]]
if len(archivo_qmd) != len(ARCHIVOS):
    errores.append(f"el .qmd tiene {len(archivo_qmd)} bloques de archivo, se esperaban {len(ARCHIVOS)}")
for i, (_, codigo, lista) in enumerate(archivo_qmd[:len(ARCHIVOS)]):
    nombre = ARCHIVOS[i]
    b = datos["bloques"][i]
    real = leer(nombre)[b["desde"] - 1:b["hasta"]]
    sin_nota = [re.sub(r"\s*(<!-- <\d+> -->|# <\d+>)$", "", l) for l in codigo.split("\n")]
    esperado = [l for l in real if l.strip()]
    if [l.rstrip() for l in sin_nota if l.strip()] != [l.rstrip() for l in esperado]:
        errores.append(f"qmd bloque {i + 1} ({nombre} {b['desde']}-{b['hasta']}): el código difiere del archivo real")
    marcas = [int(m) for m in re.findall(r"<(\d+)>", codigo)]
    puntos = [int(m) for m in re.findall(r"^(\d+)\. ", lista, re.M)]
    if marcas != puntos or marcas != list(range(1, len(marcas) + 1)):
        errores.append(f"qmd bloque {i + 1}: marcas {marcas} vs puntos {puntos}")
    if len(marcas) != len(pasos_por_bloque[i]):
        errores.append(f"qmd bloque {i + 1}: {len(marcas)} notas, el json tiene {len(pasos_por_bloque[i])} pasos")

print("\n".join(errores) if errores else "TODO BIEN: json y qmd coinciden con los archivos reales")
sys.exit(1 if errores else 0)

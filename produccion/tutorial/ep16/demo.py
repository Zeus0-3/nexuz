r"""Demo del episodio 16: exportar una sesión a Obsidian (.md), BibTeX (.bib) y RIS (.ris). Sin red.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep16\demo.py
Usa la sesión de geotermia guardada en datos/sesiones. Los archivos se escriben en una carpeta
temporal, no en resultados/.
"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

from v3 import exportar

s = json.loads(Path("datos/sesiones/20261205-213411.json").read_text(encoding="utf-8"))
regs = s["registros"]

print("== 1. La sesión ==")
print("pregunta:", s["pregunta"])
print("documentos:", len(regs), "| conceptos:", len(s["conceptos"]))

print("\n== 2. La marca de acceso (tres casos) ==")
print(exportar.marca({"abierto": True}))
print(exportar.marca({"abierto": False}))
print(exportar.marca({}))

print("\n== 3. Nota Markdown para Obsidian (primeras 12 líneas) ==")
md = exportar.a_markdown(s)
print("\n".join(md.splitlines()[:12]))
print("...")
lineas = md.splitlines()
print("\n".join(lineas[lineas.index("## Documentos"):][:4]))

print("\n== 4. Clave y primera entrada BibTeX ==")
print("clave del primer documento:", exportar.clave_bib(regs[0], 1))
print(exportar.a_bibtex(regs[:1]))

print("== 5. Primer registro RIS ==")
print(exportar.a_ris(regs[:1]))

print("== 6. Guardar los tres archivos (en una carpeta temporal) ==")
with tempfile.TemporaryDirectory() as tmp:
    exportar.RESULTADOS = Path(tmp) / "resultados"
    for ruta in exportar.guardar(s):
        p = Path(ruta)
        print(p.name, "->", p.stat().st_size, "bytes")

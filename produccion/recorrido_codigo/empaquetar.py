"""Genera recorrido_epNN.html autocontenido (JSON y código incrustados) para poder abrirlo con file://.
Uso:  python produccion/recorrido_codigo/empaquetar.py 05
      python produccion/recorrido_codigo/empaquetar.py ejemplo      (usa ejemplo/explicaciones.json)
      python produccion/recorrido_codigo/empaquetar.py todos
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
MARCA = "/*DATOS*/"


def empaquetar(nombre):
    if nombre == "ejemplo":
        ruta, salida = AQUI / "ejemplo" / "explicaciones.json", AQUI / "recorrido_ejemplo.html"
    else:
        ruta = RAIZ / "produccion" / "tutorial" / f"ep{nombre}" / "explicaciones.json"
        salida = AQUI / f"recorrido_ep{nombre}.html"
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    codigo = (RAIZ / datos["archivo"]).read_text(encoding="utf-8")
    # Aviso si el texto de una línea no coincide con el archivo (el JSON debe citar líneas reales)
    lineas = codigo.splitlines()
    for b in datos["bloques"]:
        for p in b["pasos"]:
            n = p["linea"]
            if not (1 <= n <= len(lineas)) or lineas[n - 1].strip() != p.get("codigo", "").strip():
                print(f"  aviso ep{nombre}: la línea {n} no coincide con 'codigo'")
    carga = json.dumps({"json": datos, "codigo": codigo}, ensure_ascii=False).replace("</", "<\\/")
    html = (AQUI / "recorrido.html").read_text(encoding="utf-8")
    html = html.replace(MARCA, "window.RECORRIDO_DATOS = " + carga + ";")
    salida.write_bytes(html.encode("utf-8"))  # LF
    print("listo:", salida)


if __name__ == "__main__":
    args = sys.argv[1:] or ["05"]
    if args == ["todos"]:
        args = sorted(p.parent.name[2:] for p in (RAIZ / "produccion" / "tutorial").glob("ep*/explicaciones.json"))
    for a in args:
        empaquetar(a)

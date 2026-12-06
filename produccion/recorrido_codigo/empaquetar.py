"""Genera recorrido_epNN.html autocontenido (JSON y código incrustados) para poder abrirlo con file://.
Uso:  python produccion/recorrido_codigo/empaquetar.py 05
      python produccion/recorrido_codigo/empaquetar.py ejemplo      (usa ejemplo/explicaciones.json)
      python produccion/recorrido_codigo/empaquetar.py todos
El código sale de la etiqueta git v1.0-codigo (la versión que citan los episodios), no del archivo actual.
Si un bloque no dice su "archivo", lo deduce (el archivo donde coinciden sus líneas) y lo guarda en el JSON.
"""
import json
import subprocess
import sys
from functools import cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
MARCA = "/*DATOS*/"
ETIQUETA = "v1.0-codigo"


@cache
def congelado(ruta):
    """Texto del archivo en la etiqueta congelada (None si no existe ahí)."""
    r = subprocess.run(["git", "show", f"{ETIQUETA}:{ruta}"], cwd=RAIZ, capture_output=True)
    return r.stdout.decode("utf-8").replace("\r\n", "\n") if r.returncode == 0 else None


@cache
def candidatos():
    r = subprocess.run(["git", "ls-tree", "-r", "--name-only", ETIQUETA], cwd=RAIZ, capture_output=True, text=True)
    return [f for f in r.stdout.split() if not f.startswith(("web/demo/", "web/lib/", "evaluacion/pozos/"))
            and f.endswith((".py", ".js", ".html", ".css", ".txt", ".bat", ".example", ".md", ".gitignore"))]


def aciertos(ruta, pasos):
    lineas = (congelado(ruta) or "").splitlines()
    return sum(1 <= p["linea"] <= len(lineas) and lineas[p["linea"] - 1].strip() == p.get("codigo", "").strip()
               for p in pasos)


def archivo_del_bloque(b, principal):
    if b.get("archivo"):
        return b["archivo"]
    if aciertos(principal, b["pasos"]) == len(b["pasos"]):
        return principal
    return max(candidatos(), key=lambda f: (aciertos(f, b["pasos"]), f == principal))


def empaquetar(nombre):
    if nombre == "ejemplo":
        ruta, salida = AQUI / "ejemplo" / "explicaciones.json", AQUI / "recorrido_ejemplo.html"
    else:
        ruta = RAIZ / "produccion" / "tutorial" / f"ep{nombre}" / "explicaciones.json"
        salida = AQUI / f"recorrido_ep{nombre}.html"
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    cambio = False
    for b in datos["bloques"]:
        a = archivo_del_bloque(b, datos["archivo"])
        if a != datos["archivo"] and b.get("archivo") != a:
            b["archivo"], cambio = a, True
        # Aviso si el texto de una línea no coincide con el archivo (el JSON debe citar líneas reales)
        lineas = (congelado(a) or "").splitlines()
        for p in b["pasos"]:
            n = p["linea"]
            if not (1 <= n <= len(lineas)) or lineas[n - 1].strip() != p.get("codigo", "").strip():
                print(f"  aviso ep{nombre}: {a} línea {n} no coincide con 'codigo'")
    if congelado(datos["archivo"]) is None:   # p. ej. "v3/conceptos.py y v3/aprender.py": usa el del primer bloque
        datos["archivo"], cambio = datos["bloques"][0]["archivo"], True
    if cambio:
        ruta.write_bytes((json.dumps(datos, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        print(f"  ep{nombre}: archivo por bloque guardado en {ruta.name}")
    archivos = {b.get("archivo") or datos["archivo"] for b in datos["bloques"]} | {datos["archivo"]}
    codigos = {a: congelado(a) or "" for a in archivos}
    carga = json.dumps({"json": datos, "codigo": codigos}, ensure_ascii=False).replace("</", "<\\/")
    html = (AQUI / "recorrido.html").read_text(encoding="utf-8")
    html = html.replace(MARCA, "window.RECORRIDO_DATOS = " + carga + ";")
    salida.write_bytes(html.encode("utf-8"))  # LF
    print("listo:", salida.name, "·", ", ".join(sorted(archivos)))


if __name__ == "__main__":
    args = sys.argv[1:] or ["05"]
    if args == ["todos"]:
        args = sorted(p.parent.name[2:] for p in (RAIZ / "produccion" / "tutorial").glob("ep*/explicaciones.json"))
    for a in args:
        empaquetar(a)

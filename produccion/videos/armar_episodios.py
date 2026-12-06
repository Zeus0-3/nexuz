"""Arma los videos de los 19 episodios del curso en dos fases, para usar bien la máquina:
  1. cola de grabación: junta los clips de todos los montajes (sin repetir) y graba varios a la vez;
     Edge dibuja en la GPU NVIDIA y ffmpeg codifica en la GPU Intel (ver gpu.py). Se graba cuadro por cuadro
     (grabar.py); los recorridos conviene hacerlos antes con recorrido_cuadros.py.
  2. montaje: corre armar.py por episodio, varios a la vez (los clips ya están; solo une, mezcla sonido y codifica).
Uso: python produccion/videos/armar_episodios.py [--grabadores 4] [--montadores 3] [--solo-grabar] [--con-subtitulos] [05 11 ...]
Sin voz se arman sin subtítulos (los aproximados tapan el código). Bitácora en salida/episodios.log."""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import grabar

AQUI = Path(__file__).resolve().parent
PROD = AQUI.parent
LOG = AQUI / "salida" / "episodios.log"


def anotar(linea):
    print(linea, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M ") + linea + "\n")


def clip(pieza):
    """(url a grabar, mp4 en clips/, archivo fuente) con los mismos nombres que usa armar.clip_de()."""
    tipo = pieza["tipo"]
    if tipo == "cortinilla":
        fuente = PROD / "cortinillas" / "cortinilla.html"
        return fuente.as_uri() + f"?id={pieza['id']}", AQUI / "clips" / f"cortinilla_{pieza['id']}.mp4", fuente
    if tipo == "animacion":
        fuente = PROD / "animaciones" / f"{pieza['nombre']}.html"
        return fuente.as_uri(), AQUI / "clips" / f"animacion_{pieza['nombre']}.mp4", fuente
    if tipo == "recorrido":
        ep = str(pieza["ep"]).zfill(2)
        fuente = PROD / "recorrido_codigo" / f"recorrido_ep{ep}.html"
        return fuente.as_uri(), AQUI / "clips" / f"recorrido_ep{ep}.mp4", fuente
    return None   # imagen o video ya grabado: no hay que grabar


def pendientes(eps):
    vistos = {}
    for ep in eps:
        for pieza in json.loads((AQUI / "montajes" / f"ep{ep}.json").read_text(encoding="utf-8"))["piezas"]:
            c = clip(pieza)
            if c and (not c[1].exists() or c[1].stat().st_mtime < c[2].stat().st_mtime):
                vistos[c[1].name] = c
    # los recorridos (minutos) primero, luego animaciones y cortinillas (segundos)
    return sorted(vistos.values(), key=lambda c: (not c[1].name.startswith("recorrido"), -c[2].stat().st_size))


def grabar_uno(c):
    url, mp4, _ = c
    t = time.time()
    try:
        grabar.grabar(url, mp4)
        anotar(f"grabado {mp4.name} en {(time.time() - t) / 60:.1f} min")
    except Exception as e:   # un clip que falla no detiene la cola
        anotar(f"FALLÓ al grabar {mp4.name}: {e}")


def montar(ep, extra):
    t = time.time()
    r = subprocess.run([sys.executable, str(AQUI / "armar.py"), str(AQUI / "montajes" / f"ep{ep}.json"), *extra],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    anotar(f"ep{ep} {'listo' if r.returncode == 0 else 'FALLÓ'} en {(time.time() - t) / 60:.1f} min"
           + ("" if r.returncode == 0 else "\n" + r.stderr[-1200:]))
    return r.returncode == 0


def opcion(args, nombre, defecto):
    return int(args[args.index(nombre) + 1]) if nombre in args else defecto


if __name__ == "__main__":
    args = sys.argv[1:]
    eps = [a for a in args if a.isdigit() and len(a) == 2] or [f"{i:02d}" for i in range(19)]
    LOG.parent.mkdir(exist_ok=True)
    cola = pendientes(eps)
    anotar(f"fase 1: {len(cola)} clips por grabar con {opcion(args, '--grabadores', 4)} grabadores")
    with ThreadPoolExecutor(opcion(args, "--grabadores", 4)) as pool:
        list(pool.map(grabar_uno, cola))
    if "--solo-grabar" in args:
        sys.exit()
    extra = [] if "--con-subtitulos" in args else ["--sin-subtitulos"]
    with ThreadPoolExecutor(opcion(args, "--montadores", 3)) as pool:
        bien = list(pool.map(lambda e: montar(e, extra), eps))
    anotar(f"fase 2: {sum(bien)} de {len(bien)} episodios listos en {AQUI / 'salida'}")

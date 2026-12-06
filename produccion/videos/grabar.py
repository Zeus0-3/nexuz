"""Graba una página HTML local a .webm 1920x1080 (Playwright + Edge) y la convierte a .mp4 (H.264, 30 fps).

Uso: python produccion/videos/grabar.py <archivo.html | URL> <salida.mp4> [--ms 12000] [--conserva-webm]
Espera la duración que expone la página (CORTINILLA_MS, ANIM_DURACION_MS o RECORRIDO_MS); si no
expone ninguna, usa --ms."""
import argparse
import shutil
import subprocess
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

VARIABLES = ("CORTINILLA_MS", "ANIM_DURACION_MS", "RECORRIDO_MS")
HOLGURA_MS = 600   # un poco de cola para no cortar el desvanecido final


def a_url(destino):
    if destino.startswith(("http://", "https://", "file://")):
        return destino
    return Path(destino).resolve().as_uri()


def duracion_pagina(pg, ms_defecto):
    for _ in range(40):   # hasta 4 s esperando a que la página publique su duración
        for nombre in VARIABLES:
            valor = pg.evaluate(f"window.{nombre} || 0")
            if valor:
                return int(valor)
        pg.wait_for_timeout(100)
    if not ms_defecto:
        raise RuntimeError("La página no expone su duración; pasa --ms.")
    return ms_defecto


def grabar(destino, salida_mp4, ms=None, conserva_webm=False):
    salida_mp4 = Path(salida_mp4)
    salida_mp4.parent.mkdir(parents=True, exist_ok=True)
    carpeta = salida_mp4.parent / f"_tmp_{salida_mp4.stem}"
    shutil.rmtree(carpeta, ignore_errors=True)
    with sync_playwright() as p:
        navegador = p.chromium.launch(channel="msedge")
        contexto = navegador.new_context(viewport={"width": 1920, "height": 1080},
                                         record_video_dir=str(carpeta),
                                         record_video_size={"width": 1920, "height": 1080})
        t0 = time.time()
        pg = contexto.new_page()
        pg.goto(a_url(destino))
        pg.wait_for_load_state("load")
        if pg.evaluate("typeof window.RECORRIDO_LISTO") != "undefined":
            pg.wait_for_function("window.RECORRIDO_LISTO === true", timeout=10000)
        recorte = time.time() - t0   # lo grabado antes de que la página arrancara
        total = duracion_pagina(pg, ms)
        pg.wait_for_timeout(total + HOLGURA_MS)
        contexto.close()   # cierra y guarda el .webm
        navegador.close()
    webm = next(carpeta.glob("*.webm"))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{recorte:.2f}", "-i", str(webm),
           "-t", f"{(total + HOLGURA_MS) / 1000:.2f}", "-vf", "fps=30,scale=1920:1080,format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-an", str(salida_mp4)]
    subprocess.run(cmd, check=True)
    if conserva_webm:
        shutil.move(str(webm), salida_mp4.with_suffix(".webm"))
    shutil.rmtree(carpeta, ignore_errors=True)
    return salida_mp4


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("destino")
    ap.add_argument("salida")
    ap.add_argument("--ms", type=int, default=None)
    ap.add_argument("--conserva-webm", action="store_true")
    a = ap.parse_args()
    print(grabar(a.destino, a.salida, a.ms, a.conserva_webm))

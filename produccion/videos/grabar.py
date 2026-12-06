"""Graba una página HTML local a .mp4 1920x1080, 30 fps (Playwright + Edge, H.264 por GPU).

Modo normal (cuadro por cuadro): reloj virtual de Playwright (page.clock: setTimeout, requestAnimationFrame, Date)
+ animaciones CSS congeladas y avanzadas a mano; se toma una captura por cuadro. Sale exacto aunque la máquina
esté ocupada y no tarda lo que dura el video. Para páginas largas (más de MAX_CUADROS_MS) o con --tiempo-real
se graba en tiempo real con el video de Playwright, como antes. [probado 6-dic-2026]
Uso: python produccion/videos/grabar.py <archivo.html | URL> <salida.mp4> [--ms 12000] [--tiempo-real] [--conserva-webm]
Espera la duración que expone la página (CORTINILLA_MS, ANIM_DURACION_MS o RECORRIDO_MS); si no
expone ninguna, usa --ms."""
import argparse
import shutil
import subprocess
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

from gpu import NAVEGADOR, codec   # dibuja en la GPU NVIDIA y codifica en la GPU Intel

VARIABLES = ("CORTINILLA_MS", "ANIM_DURACION_MS", "RECORRIDO_MS")
HOLGURA_MS = 600   # un poco de cola para no cortar el desvanecido final
FPS = 30
MAX_CUADROS_MS = 120000   # más largo que esto: tiempo real (los recorridos se hacen con recorrido_cuadros.py)
# Congela las animaciones CSS nuevas y avanza dt ms las ya congeladas (las del reloj virtual las mueve page.clock)
AVANZA_CSS = """dt => { window._vistas = window._vistas || new WeakSet();
  document.getAnimations().forEach(a => { if (!window._vistas.has(a)) { window._vistas.add(a); a.pause(); a.currentTime = 0; }
                                          else a.currentTime = (a.currentTime || 0) + dt; }); }"""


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


def grabar(destino, salida_mp4, ms=None, conserva_webm=False, tiempo_real=False):
    """Cuadro por cuadro si la página es corta; si no, en tiempo real."""
    if not tiempo_real:
        hecho = grabar_cuadros(destino, salida_mp4, ms)
        if hecho:
            return hecho
    return grabar_tiempo_real(destino, salida_mp4, ms, conserva_webm)


def grabar_cuadros(destino, salida_mp4, ms=None):
    salida_mp4 = Path(salida_mp4)
    salida_mp4.parent.mkdir(parents=True, exist_ok=True)
    carpeta = salida_mp4.parent / f"_cuadros_{salida_mp4.stem}"
    shutil.rmtree(carpeta, ignore_errors=True)
    carpeta.mkdir()
    with sync_playwright() as p:
        navegador = p.chromium.launch(channel="msedge", args=NAVEGADOR)
        pg = navegador.new_page(viewport={"width": 1920, "height": 1080})
        pg.clock.install(time=0)
        pg.clock.pause_at(1000)            # tiempo congelado: solo avanza con run_for
        pg.goto(a_url(destino))
        pg.wait_for_load_state("load")
        pg.evaluate("document.fonts.ready.then(() => true)")
        total = 0
        for _ in range(40):                # la duración puede publicarse dentro de un temporizador
            total = max(int(pg.evaluate(f"window.{n} || 0")) for n in VARIABLES) or 0
            if total:
                break
            pg.clock.run_for(50)
        total = total or ms
        if not total or total > MAX_CUADROS_MS or pg.evaluate("typeof window.RECORRIDO_LISTO") != "undefined":
            navegador.close()
            shutil.rmtree(carpeta, ignore_errors=True)
            return None
        for k in range(int((total + HOLGURA_MS) * FPS / 1000)):
            dt = round((k + 1) * 1000 / FPS) - round(k * 1000 / FPS)   # 33 o 34 ms enteros, sin desfase
            pg.evaluate(AVANZA_CSS, dt)
            pg.screenshot(path=str(carpeta / f"{k:05d}.jpg"), type="jpeg", quality=92)
            pg.clock.run_for(dt)
        navegador.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(carpeta / "%05d.jpg"),
                    "-vf", "scale=1920:1080", *codec(), "-an", str(salida_mp4)], check=True)
    shutil.rmtree(carpeta, ignore_errors=True)
    return salida_mp4


def grabar_tiempo_real(destino, salida_mp4, ms=None, conserva_webm=False):
    salida_mp4 = Path(salida_mp4)
    salida_mp4.parent.mkdir(parents=True, exist_ok=True)
    carpeta = salida_mp4.parent / f"_tmp_{salida_mp4.stem}"
    shutil.rmtree(carpeta, ignore_errors=True)
    with sync_playwright() as p:
        navegador = p.chromium.launch(channel="msedge", args=NAVEGADOR)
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
           "-t", f"{(total + HOLGURA_MS) / 1000:.2f}", "-vf", "fps=30,scale=1920:1080",
           *codec(), "-an", str(salida_mp4)]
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
    ap.add_argument("--tiempo-real", action="store_true")
    a = ap.parse_args()
    print(grabar(a.destino, a.salida, a.ms, a.conserva_webm, a.tiempo_real))

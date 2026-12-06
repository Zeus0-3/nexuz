"""Graba un recorrido de código SIN tiempo real: cuadro por cuadro, exacto aunque la máquina esté ocupada.

Por cada paso: oprime → en el recorrido (pausado), congela las transiciones CSS (document.getAnimations) y las
avanza a mano tomando capturas; luego el cuadro final se sostiene lo que dura el paso. ffmpeg une las capturas con
su duración y codifica en la GPU (gpu.py). Sale con el mismo nombre que usa armar.py: clips/recorrido_epNN.mp4.
Uso: python produccion/videos/recorrido_cuadros.py 05 11 | todos   [--hilos 4]
Un recorrido de 20 min sale en ~2–4 min (antes: 20 min de grabación en tiempo real, con saltos si había carga)."""
import json
import math
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from playwright.sync_api import sync_playwright

from gpu import NAVEGADOR, codec

AQUI = Path(__file__).resolve().parent
PROD = AQUI.parent
PORTADA_S = 6.0          # igual que PORTADA_MS de recorrido.html
FPS_TRANSICION = 15      # cuadros por segundo dentro de cada transición

CONGELA = """() => Math.max(0, ...document.getAnimations().map(a => { a.pause(); a.currentTime = 0;
                 return a.effect.getComputedTiming().endTime; }))"""
MUEVE = "t => document.getAnimations().forEach(a => a.currentTime = t)"
TERMINA = "() => document.getAnimations().forEach(a => a.finish())"


def duraciones(ep):
    """Milisegundos de cada paso, con la misma fórmula que recorrido.html."""
    datos = json.loads((PROD / "tutorial" / f"ep{ep}" / "explicaciones.json").read_text(encoding="utf-8"))
    return [max(5000, min(9000, 2800 + 38 * len(p["que_hace"] + p["para_que"] + p["resultado"])))
            for b in datos["bloques"] for p in b["pasos"]]


def grabar(ep):
    html = PROD / "recorrido_codigo" / f"recorrido_ep{ep}.html"
    cuadros = AQUI / "clips" / f"_cuadros_ep{ep}"
    shutil.rmtree(cuadros, ignore_errors=True)
    cuadros.mkdir(parents=True)
    lista = []   # (archivo, segundos en pantalla)

    with sync_playwright() as p:
        nav = p.chromium.launch(channel="msedge", args=NAVEGADOR)
        pg = nav.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto(html.as_uri() + "?paso=-1")
        pg.wait_for_function("window.RECORRIDO_LISTO === true")
        pg.evaluate("document.fonts.ready.then(() => true)")
        pg.wait_for_timeout(800)

        def captura(segundos):
            f = cuadros / f"{len(lista):05d}.jpg"
            pg.screenshot(path=str(f), type="jpeg", quality=92)
            lista.append((f, segundos))

        captura(PORTADA_S)
        for ms in duraciones(ep):
            pg.keyboard.press("ArrowRight")
            fin = pg.evaluate(CONGELA)                     # ms que dura la transición más larga
            n = max(1, math.ceil(fin / 1000 * FPS_TRANSICION))
            for k in range(1, n + 1):
                pg.evaluate(MUEVE, fin * k / n)
                captura(1 / FPS_TRANSICION)
            pg.evaluate(TERMINA)
            f, s = lista[-1]                               # el último cuadro se sostiene el resto del paso
            lista[-1] = (f, s + max(0, ms / 1000 - n / FPS_TRANSICION))
        nav.close()

    texto = "".join(f"file '{f.name}'\nduration {s:.4f}\n" for f, s in lista) + f"file '{lista[-1][0].name}'\n"
    (cuadros / "lista.txt").write_bytes(texto.encode("utf-8"))
    mp4 = AQUI / "clips" / f"recorrido_ep{ep}.mp4"
    total = sum(s for _, s in lista)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt",
                    "-vf", "fps=30,scale=1920:1080", "-t", f"{total:.3f}", *codec(), "-an", str(mp4)],
                   check=True, cwd=cuadros)   # -t: el concat repite el último cuadro al final
    shutil.rmtree(cuadros, ignore_errors=True)
    print(f"ep{ep}: {len(lista)} capturas, {total / 60:.1f} min de video -> {mp4.name}", flush=True)
    return mp4


if __name__ == "__main__":
    args = sys.argv[1:]
    hilos = int(args[args.index("--hilos") + 1]) if "--hilos" in args else 4
    eps = [a for a in args if a.isdigit() and len(a) == 2]
    if "todos" in args:
        eps = sorted(p.parent.name[2:] for p in (PROD / "tutorial").glob("ep*/explicaciones.json"))
    eps.sort(key=lambda e: -len(duraciones(e)))   # los largos primero
    with ThreadPoolExecutor(hilos) as pool:
        list(pool.map(grabar, eps))

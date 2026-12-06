"""Recorre NexuZ completo en un navegador real (Playwright + Edge), como lo haría una persona.
Sirve de prueba (avisa errores de la consola) y de grabadora para los videos y capturas.

Uso: python pruebas/recorrido_app.py "<pregunta>" [--llm] [--video] [--lento]
Capturas en pruebas/salida/ (y el video .webm si se pide). Usa el .venv de NexuZ para el servidor."""
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "pruebas" / "salida"
URL = "http://127.0.0.1:8000"


def arrancar_servidor():
    python = RAIZ / ".venv" / "Scripts" / "python.exe"
    entorno = {**os.environ, "NEXUZ_SIN_NAVEGADOR": "1", "PYTHONIOENCODING": "utf-8"}
    proceso = subprocess.Popen([str(python), "-m", "v3.servidor"], cwd=RAIZ, env=entorno)
    for _ in range(60):   # espera hasta 30 s a que cargue scikit-learn y abra el puerto
        try:
            urllib.request.urlopen(URL, timeout=1)
            return proceso
        except OSError:
            time.sleep(0.5)
    raise RuntimeError("El servidor de NexuZ no arrancó.")


def recorrer(pregunta, con_llm=False, video=False, lento=False):
    SALIDA.mkdir(parents=True, exist_ok=True)
    errores, foto = [], lambda nombre: pg.screenshot(path=str(SALIDA / f"{nombre}.png"))
    pausa = 900 if lento else 250   # en video, más lento para que se lea
    servidor = arrancar_servidor()
    try:
        with sync_playwright() as p:
            navegador = p.chromium.launch(channel="msedge")
            contexto = navegador.new_context(viewport={"width": 1440, "height": 900},
                                             record_video_dir=str(SALIDA) if video else None,
                                             record_video_size={"width": 1440, "height": 900})
            pg = contexto.new_page()
            pg.on("console", lambda m: m.type == "error" and errores.append(m.text))
            pg.on("pageerror", lambda e: errores.append(str(e)))
            pg.goto(URL)
            pg.wait_for_timeout(pausa)
            foto("01_inicio")
            pg.click("text=Científico")
            pg.fill("#pregunta", "")
            pg.type("#pregunta", pregunta, delay=60 if lento else 0)
            foto("02_pregunta")
            pg.click("text=Siguiente")
            pg.wait_for_selector("#espera.activo")
            foto("03_espera")
            if not con_llm:
                pg.click("text=Seguir sin LLM")
            pg.wait_for_selector("#enfoque.activo", timeout=240_000)
            pg.wait_for_timeout(pausa)
            foto("04_enfoque")
            pg.click("#opciones .caja >> nth=0")
            for ronda in (1, 2, 3):
                pg.wait_for_selector("#tarjetas.activo", timeout=60_000)
                pg.wait_for_timeout(pausa)
                foto(f"05_ronda{ronda}")
                for k in range(40):   # alterna: se queda con 2 de cada 3
                    if not pg.locator("#tarjetas.activo").count():
                        break
                    pg.keyboard.press("ArrowLeft" if k % 3 == 2 else "ArrowRight")
                    pg.wait_for_timeout(450 if not lento else 900)
                if pg.locator("#resultado.activo").count():
                    break
            pg.wait_for_selector("#resultado.activo", timeout=60_000)
            pg.wait_for_timeout(2500)   # que el grafo se acomode
            foto("06_resultado")
            pg.click("text=Exportar")
            pg.wait_for_timeout(1500)
            foto("07_exportado")
            print("archivos:", pg.text_content("#archivos"))
            contexto.close()
            navegador.close()
    finally:
        servidor.terminate()
    print("errores de consola:", errores or "ninguno")
    return errores


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(1 if recorrer(args[0] if args else "agrivoltaic", "--llm" in sys.argv,
                           "--video" in sys.argv, "--lento" in sys.argv) else 0)

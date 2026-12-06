"""Abre _sitio/ en Edge y revisa que cada pieza cargue sin errores (portada, demo, curso, manual, presentación).
Uso: python pruebas/revisar_sitio.py [url]  (sin url: sirve _sitio/ en local; antes: publicar/armar_sitio.py). Capturas en pruebas/salida/sitio_*.png"""
import subprocess, sys, time, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "pruebas" / "salida"
URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8090/"
PAGINAS = ["", "app/?demo", "curso/", "manual/", "presentacion/", "curso/ep05-tfidf.html"]

srv = None if len(sys.argv) > 1 else subprocess.Popen([sys.executable, "-m", "http.server", "8090", "-d", str(RAIZ / "_sitio")],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(30):
    try: urllib.request.urlopen(URL); break
    except OSError: time.sleep(1)
SALIDA.mkdir(parents=True, exist_ok=True)
fallas = []
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": 1440, "height": 900})
    pg.on("console", lambda m: m.type == "error" and "404" not in m.text and fallas.append(f"{pg.url}: {m.text}"))
    pg.on("response", lambda r: r.status >= 400 and "favicon" not in r.url and fallas.append(f"{r.status} {r.url}"))
    for i, ruta in enumerate(PAGINAS):
        pg.goto(URL + ruta, wait_until="networkidle")
        if ruta.startswith("app"):   # abrir la primera sesión de la demo y llegar al enfoque
            pg.wait_for_selector("#historial .sesion", timeout=10000)
            pg.wait_for_selector(".guia.abierta", state="attached", timeout=5000)   # la guía se abre sola en la demo
            pg.keyboard.press("Escape")
            pg.locator("#historial .sesion").first.click()
            time.sleep(1.5)
        pg.screenshot(path=str(SALIDA / f"sitio_{i}.png"))
    nav.close()
srv and srv.terminate()
print("\n".join(fallas) or "sin errores")

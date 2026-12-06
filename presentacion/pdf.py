"""Exporta la presentación a PDF (una página 1920x1080 por diapositiva). Uso: python pdf.py [salida.pdf]"""
import pathlib, sys, tempfile, time
from playwright.sync_api import sync_playwright
from PIL import Image
AQUI = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / "NexuZ_presentacion.pdf"
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    b = p.chromium.launch(channel="msedge")
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto((AQUI / "NexuZ_presentacion.html").as_uri() + "?pdf=1", wait_until="load")
    pg.evaluate("document.fonts.ready"); time.sleep(0.5)
    n = pg.evaluate("slides.length"); fotos = []
    for i in range(n):
        pg.evaluate(f"go({i})"); time.sleep(0.4)   # cortinillas ya en estado final (?pdf=1)
        f = pathlib.Path(tmp) / f"{i:03d}.png"; pg.screenshot(path=str(f)); fotos.append(f)
    b.close()
    if not fotos: sys.exit("No hay diapositivas: corre armar.py y llena los capítulos.")
    ims = [Image.open(f).convert("RGB") for f in fotos]
    ims[0].save(OUT, save_all=True, append_images=ims[1:], resolution=144)
print(n, "páginas ->", OUT)

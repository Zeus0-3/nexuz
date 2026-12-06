"""Prueba del motor con Playwright+Edge: capturas en capturas/. Uso: python probar.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
AQUI = Path(__file__).resolve().parent
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": 1920, "height": 1080})
    errores = []
    pg.on("pageerror", lambda e: errores.append(str(e)))
    for nombre, pasos in (("ep05", [None, 0, 5, 12]), ("ejemplo", [None, 2, 4])):
        pg.goto((AQUI / f"recorrido_{nombre}.html").as_uri() + "?paso=-1")
        pg.wait_for_function("window.RECORRIDO_LISTO")
        print(nombre, "RECORRIDO_MS =", pg.evaluate("window.RECORRIDO_MS"), "pasos =", pg.evaluate("window.RECORRIDO_PASOS"))
        for n in pasos:
            pg.goto((AQUI / f"recorrido_{nombre}.html").as_uri() + f"?paso={-1 if n is None else n}")
            pg.wait_for_function("window.RECORRIDO_LISTO"); pg.wait_for_timeout(1500)
            pg.screenshot(path=str(AQUI / "capturas" / f"{nombre}_{'portada' if n is None else n}.png"))
    # avance automático y flechas
    pg.goto((AQUI / "recorrido_ejemplo.html").as_uri() + "?ms=800&portada=500")
    pg.wait_for_function("window.RECORRIDO_LISTO")
    print("ms ejemplo con ?ms=800:", pg.evaluate("window.RECORRIDO_MS"))
    pg.wait_for_timeout(2200); print("auto:", pg.inner_text("#p1")[:50])
    pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(300); print("flecha:", pg.inner_text("#p1")[:50])
    pg.wait_for_function("window.RECORRIDO_FIN", timeout=8000); print("fin ok")
    print("errores:", errores)
    nav.close()

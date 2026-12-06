"""Prueba la guía de la demo (web/guia.js) en Edge con Playwright, sin el backend de Python.
Sirve web/ con http.server en un puerto libre, abre index.html?demo y recorre guía + demo:
inicio → sesión → enfoque → opción → tarjetas (3 rondas) → resultado. Revisa que el foco caiga
sobre el elemento de cada paso, que las teclas no muevan la tarjeta de atrás y que «No volver a mostrar» se guarde.

Uso: python pruebas/probar_guia.py      Capturas: pruebas/salida/guia_*.png. Falla si hay errores en la consola."""
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "pruebas" / "salida"
fallas = []


def puerto_libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def servir(puerto):
    proceso = subprocess.Popen([sys.executable, "-m", "http.server", str(puerto), "--bind", "127.0.0.1",
                                "--directory", str(RAIZ / "web")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(40):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{puerto}/index.html", timeout=1)
            return proceso
        except OSError:
            time.sleep(0.25)
    proceso.kill()
    raise RuntimeError("http.server no respondió")


def revisa(cond, texto):
    print(("ok   " if cond else "FALLA ") + texto)
    if not cond:
        fallas.append(texto)


def foco_sobre(pg, pantalla, k):
    """¿El hueco iluminado rodea al elemento del paso k? (sin elemento: tarjeta centrada). Espera hasta 4 s."""
    try:
        pg.wait_for_function("""([p, k]) => {
      const sel = PASOS[p][k].sel, el = sel && document.querySelector(sel), a = el && el.getBoundingClientRect();
      const t = document.querySelector('.guia-tarjeta');
      if (!a || !a.width) return t.dataset.lado === 'centro';
      const f = document.querySelector('.guia-foco').getBoundingClientRect();
      return Math.abs(a.left - f.left - 8) < 4 && Math.abs(a.top - f.top - 8) < 4 && Math.abs(a.width + 16 - f.width) < 4;
    }""", arg=[pantalla, k], timeout=4000)
        return True
    except Exception:
        return False


def recorrer_guia(pg, pantalla, al_final):
    """Avanza la guía de una pantalla con «Siguiente», captura cada paso y en el último hace al_final()."""
    pg.wait_for_selector(".guia.abierta", state="attached", timeout=5000)
    total = pg.evaluate(f"PASOS.{pantalla}.length")
    for k in range(total):
        pg.wait_for_timeout(900)   # que termine de deslizarse el foco
        revisa(pg.text_content(".guia-cuenta") == f"{k + 1} de {total}", f"{pantalla}: paso {k + 1} de {total}")
        revisa(foco_sobre(pg, pantalla, k), f"{pantalla}: foco sobre el elemento del paso {k + 1}")
        pg.screenshot(path=str(SALIDA / f"guia_{pantalla}_{k + 1}.png"))
        if k < total - 1:
            pg.click(".guia-sig")
    al_final()
    pg.wait_for_timeout(400)


def probar():
    SALIDA.mkdir(parents=True, exist_ok=True)
    puerto = puerto_libre()
    url = f"http://127.0.0.1:{puerto}/index.html?demo"
    errores = []
    servidor = servir(puerto)
    try:
        with sync_playwright() as p:
            navegador = p.chromium.launch(channel="msedge")
            pg = navegador.new_page(viewport={"width": 1440, "height": 900})
            pg.on("console", lambda m: m.type == "error" and errores.append(m.text))
            pg.on("pageerror", lambda e: errores.append(str(e)))
            pg.goto(url)

            # Inicio: bienvenida, chips, aviso de demo y clic en la primera sesión.
            pg.wait_for_selector("#historial .sesion")
            recorrer_guia(pg, "inicio", lambda: pg.click("#historial .sesion >> nth=0"))

            # Enfoque: grupos, mapa y clic en la primera opción.
            pg.wait_for_selector("#enfoque.activo")
            recorrer_guia(pg, "enfoque", lambda: pg.click("#opciones .caja >> nth=0"))

            # Tarjetas: con la guía abierta, Enter/→ avanzan la guía y no mueven la tarjeta.
            pg.wait_for_selector("#tarjetas.activo")
            pg.wait_for_selector(".guia.abierta", state="attached")
            antes = pg.text_content("#cuenta")
            pg.keyboard.press("ArrowRight")
            pg.keyboard.press("ArrowLeft")
            pg.wait_for_timeout(500)
            revisa(pg.text_content("#cuenta") == antes and pg.text_content(".guia-cuenta").startswith("1 "),
                   "tarjetas: → y ← mueven la guía, no la tarjeta")
            recorrer_guia(pg, "tarjetas", lambda: pg.click("#tarjetas button.si"))
            revisa(not pg.locator(".guia.abierta").count(), "tarjetas: el clic en «Me lo quedo» cierra la guía")
            repetida = False
            for _ in range(200):   # termina las 3 rondas con el teclado
                if pg.locator("#resultado.activo").count():
                    break
                if pg.evaluate("() => !!mazo[pos] && !!document.querySelector('#tarjetas.activo')"):   # aún hay tarjeta
                    repetida |= pg.locator(".guia.abierta").count() > 0
                    pg.keyboard.press("ArrowRight")
                pg.wait_for_timeout(380)
            revisa(not repetida, "tarjetas: rondas 2 y 3 sin guía repetida")

            # Resultado: grafo, lista, exportar y cierre.
            pg.wait_for_selector("#resultado.activo", timeout=20_000)
            pg.wait_for_timeout(2500)   # que el grafo se acomode
            recorrer_guia(pg, "resultado", lambda: pg.click(".guia-sig"))
            revisa(not pg.locator(".guia.abierta").count(), "resultado: «Listo» cierra la guía")
            pg.screenshot(path=str(SALIDA / "guia_resultado_sin_guia.png"))

            # En la demo los controles recortan el resultado ya calculado.
            pg.select_option("#n", "5")
            pg.wait_for_timeout(800)
            revisa(pg.locator("#lectura .doc").count() == 5, "«Artículos» = 5 deja 5 en la lista")
            pg.eval_on_selector("#conceptos", "e => { e.value = 10; e.dispatchEvent(new Event('change')); }")
            pg.wait_for_timeout(800)
            revisa(pg.evaluate("red.body.data.nodes.length") == 11, "«Conceptos» = 10 deja la pregunta y 10 conceptos")

            # Botón «Guía» reabre; Esc cierra.
            pg.click(".guia-boton")
            revisa(pg.locator(".guia.abierta").count() == 1, "el botón «Guía» la reabre")
            pg.keyboard.press("Escape")
            revisa(not pg.locator(".guia.abierta").count(), "Esc la cierra")

            # «No volver a mostrar»: al recargar ya no se abre sola.
            pg.click(".guia-boton")
            pg.check(".guia-casilla input")
            pg.click(".guia-saltar")
            pg.reload()
            pg.wait_for_timeout(1200)
            revisa(not pg.locator(".guia.abierta").count(), "«No volver a mostrar» se respeta al recargar")
            pg.close()

            # Pantalla chica: tarjeta abajo a ancho completo.
            movil = navegador.new_page(viewport={"width": 390, "height": 844})
            movil.on("console", lambda m: m.type == "error" and errores.append(m.text))
            movil.on("pageerror", lambda e: errores.append(str(e)))
            movil.goto(url)
            movil.wait_for_selector(".guia.abierta", state="attached")
            movil.wait_for_timeout(800)
            movil.screenshot(path=str(SALIDA / "guia_movil_1.png"))
            for _ in range(3):
                movil.click(".guia-sig")
            movil.wait_for_timeout(900)
            movil.screenshot(path=str(SALIDA / "guia_movil_4.png"))
            caja = movil.locator(".guia-tarjeta").bounding_box()
            revisa(caja["width"] > 360 and caja["y"] + caja["height"] > 820, "móvil: tarjeta abajo a ancho completo")
            navegador.close()
    finally:
        servidor.kill()
    print("errores de consola:", errores or "ninguno")
    return errores + fallas


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(1 if probar() else 0)

"""Demo del episodio 12: el servidor local. Sin navegador, sin internet y sin tocar tus sesiones.
Correr desde la raíz del repo: .venv/Scripts/python.exe produccion/tutorial/ep12/demo.py
"""
import json
import os
import sys
import tempfile
import threading
import urllib.request
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo
os.environ["NEXUZ_SIN_NAVEGADOR"] = "1"

import httpx

from pasos import RAIZ
from v3 import fuentes, servidor, sesion


class Respuesta429:
    status_code = 429


httpx.get = lambda *a, **k: Respuesta429()   # cualquier salida a internet responde "se acabó el saldo"
fuentes.REGISTRO = Path(tempfile.mkdtemp()) / "registro.csv"   # no tocamos la bitácora real
sesion.SESIONES = Path(tempfile.mkdtemp())                      # ni las sesiones reales

PUERTO = 8765
srv = ThreadingHTTPServer(("127.0.0.1", PUERTO), partial(servidor.Manejador, directory=str(RAIZ / "web")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{PUERTO}"


def post(ruta, datos):
    """Hace lo que hace la página: manda JSON con POST y lee el JSON de vuelta."""
    pedido = urllib.request.Request(BASE + ruta, data=json.dumps(datos).encode("utf-8"),
                                    headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(pedido) as r:
        return r.status, json.loads(r.read().decode("utf-8"))


CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'

print("== 1. Las rutas del servidor ==")
print(sorted(servidor.RUTAS))

print("\n== 2. GET: el servidor entrega la página (web/index.html) ==")
with urllib.request.urlopen(BASE + "/") as r:
    cuerpo = r.read()
    print("código:", r.status, "| tipo:", r.headers["Content-Type"], "| bytes:", len(cuerpo))
    print("empieza con:", cuerpo[:15].decode("utf-8"))

print("\n== 3. POST /historial: todavía no hay sesiones (carpeta temporal) ==")
print(post("/historial", {}))

print("\n== 4. POST /nueva: busca con la caché y guarda la sesión ==")
codigo, resp = post("/nueva", {"pregunta": CONSULTA, "intencion": "como_lo_hicieron"})
print("código HTTP:", codigo)
print("paso:", resp["paso"], "| registros:", len(resp["registros"]), "| id con forma AAAAMMDD-HHMMSS:", len(resp["id"]) == 15)
print("primer título:", resp["registros"][0]["titulo"])

print("\n== 5. POST /historial y POST /abrir: ahora sí hay una sesión ==")
historial = post("/historial", {})[1]
print("sesiones:", len(historial), "| claves de cada una:", sorted(historial[0]))
abierta = post("/abrir", {"id": resp["id"]})[1]
print("al abrir, paso:", abierta["paso"])

print("\n== 6. Errores: la página no se congela ==")
print("consulta sin caché ->", post("/nueva", {"pregunta": "consulta de prueba sin caché"}))
print("ruta que no existe ->", post("/ruta_inexistente", {}))
print("abrir una sesión que no existe ->", list(post("/abrir", {"id": "no-existe"})[1]))
print("¿el servidor sigue vivo? /historial ->", len(post("/historial", {})[1]), "sesión")

srv.shutdown()
print("\nServidor cerrado.")

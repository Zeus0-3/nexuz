"""v3. Servidor local (biblioteca estándar): entrega web/ y responde a la página en JSON."""
import json
import os
import webbrowser
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

from pasos import RAIZ
from v3 import flujo, sesion
from v3.fuentes import SinSaldo

# Una ruta por paso. Cada paso queda guardado en datos/sesiones/<id>.json.
RUTAS = {"/nueva": sesion.nueva, "/historial": lambda d: sesion.historial(),
         "/abrir": lambda d: sesion.abrir(d["id"]).get("vista") or {"paso": "buscado", "id": d["id"]},
         "/enfoque": flujo.enfoque, "/elegir": flujo.elegir, "/ronda": flujo.ronda,
         "/resultado": flujo.resultado, "/exportar": flujo.exportar_sesion}


class Manejador(SimpleHTTPRequestHandler):
    def do_POST(self):
        datos = json.loads(self.rfile.read(int(self.headers["Content-Length"])) or "{}")
        try:
            respuesta = RUTAS[self.path](datos)
        except SinSaldo as error:   # 429: aviso grande en la página
            respuesta = {"error": str(error), "sin_saldo": True}
        except Exception as error:   # la página muestra el aviso y no se congela
            respuesta = {"error": str(error)}
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(respuesta, ensure_ascii=False).encode("utf-8"))

    def log_message(self, *args):
        pass


def iniciar(puerto=8000):
    servidor = ThreadingHTTPServer(("127.0.0.1", puerto), partial(Manejador, directory=str(RAIZ / "web")))
    print(f"NexuZ abierto en http://127.0.0.1:{puerto}  (Ctrl+C para cerrar)", flush=True)
    if not os.getenv("NEXUZ_SIN_NAVEGADOR"):   # las pruebas automáticas abren su propio navegador
        webbrowser.open(f"http://127.0.0.1:{puerto}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("NexuZ cerrado.")


if __name__ == "__main__":
    iniciar()

"""Paso 8. Servidor local pequeño (solo biblioteca estándar) para que los botones de la página
funcionen: buscar, refinar con un clic, etiquetar Sí/No y calcular la evaluación.
Solo escucha en esta computadora (127.0.0.1)."""
import json
import webbrowser
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler

from pasos.paso5_pagina import RESULTADOS
from pasos.paso6_metricas import guardar_etiqueta


class Manejador(SimpleHTTPRequestHandler):
    """GET entrega las páginas de resultados/. POST recibe JSON de los botones y responde JSON."""

    def do_POST(self):
        datos = json.loads(self.rfile.read(int(self.headers["Content-Length"])) or "{}")
        try:
            if self.path == "/buscar":
                respuesta = {"pagina": self.server.generar(datos["base"], datos["terminos"])}
            elif self.path == "/etiqueta":
                respuesta = guardar_etiqueta(datos["pozo"], datos.get("openalex_id"), datos.get("relevante"))
            elif self.path == "/evaluar":
                respuesta = {"html": a_html(self.server.evaluar())}
            else:
                respuesta = {"error": "Ruta desconocida"}
        except (SystemExit, Exception) as error:   # sys.exit() de los pasos también llega aquí
            respuesta = {"error": str(error)}
        cuerpo = json.dumps(respuesta, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, *args):   # no llenar la terminal con cada petición
        pass


def a_html(resultado):
    """Convierte las tablas de evaluar() en HTML para mostrarlas en la página."""
    partes = []
    for titulo, valor in resultado.items():
        contenido = valor.to_html() if hasattr(valor, "to_html") else str(valor)
        partes.append(f"<h4>{titulo}</h4>{contenido}")
    return "".join(partes)


def iniciar(pagina, generar, evaluar, puerto=8000):
    """Abre el navegador en la página y atiende los botones hasta que se presione Ctrl+C."""
    servidor = HTTPServer(("127.0.0.1", puerto), partial(Manejador, directory=str(RESULTADOS)))
    servidor.generar, servidor.evaluar = generar, evaluar
    direccion = f"http://127.0.0.1:{puerto}/{pagina}"
    print(f"NexuZ abierto en {direccion}  (Ctrl+C para cerrar)")
    webbrowser.open(direccion)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("NexuZ cerrado.")

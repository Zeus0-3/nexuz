"""Graba un recorrido real por tema (de evaluacion/temas.json) para la demo de GitHub Pages.
Uso: python -m pruebas.grabar_demo   ->  web/demo/sesiones.json y web/demo/<id>/{enfoque,tarjetas1..3,resultado}.json
Elige el primer enfoque y se queda con 2 de cada 3 tarjetas. Usa la caché: no gasta saldo si ya se buscó."""
import json
import shutil
import time

from pasos import RAIZ
from v3 import flujo, sesion

DEMO = RAIZ / "web" / "demo"


def escribir(carpeta, nombre, vista):
    (carpeta / f"{nombre}.json").write_text(json.dumps(vista, ensure_ascii=False), encoding="utf-8")


def grabar(tema):
    s = sesion.nueva({"modo": "cientifico", "tipo": "articulo", "pregunta": tema["consulta"]})
    carpeta = DEMO / s["id"]
    carpeta.mkdir(parents=True)
    escribir(carpeta, "enfoque", flujo.enfoque({"id": s["id"], "sin_llm": True}))
    v = flujo.elegir({"id": s["id"], "opcion": 0})
    for ronda in (1, 2, 3):
        escribir(carpeta, f"tarjetas{ronda}", v)
        indices = [t["i"] for t in v["tarjetas"]]
        v = flujo.ronda({"id": s["id"], "dejados": [i for k, i in enumerate(indices) if k % 3 != 2],
                         "tirados": [i for k, i in enumerate(indices) if k % 3 == 2]})
    escribir(carpeta, "resultado", v)
    time.sleep(1)   # el id de sesión es la hora al segundo: así no se repite
    return {"id": s["id"], "fecha": s["fecha"], "modo": tema["tema"], "pregunta": tema["consulta"], "paso": "demo"}


if __name__ == "__main__":
    shutil.rmtree(DEMO, ignore_errors=True)
    temas = json.loads((RAIZ / "evaluacion" / "temas.json").read_text(encoding="utf-8"))
    sesiones = [grabar(t) for t in temas]
    escribir(DEMO, "sesiones", sesiones)
    print(len(sesiones), "sesiones grabadas en", DEMO)

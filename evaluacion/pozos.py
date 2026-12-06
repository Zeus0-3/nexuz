"""Arma el pozo ciego de cada tema de evaluacion/temas.json y una página para calificarlo.
Uso: python -m evaluacion.pozos   ->  evaluacion/pozos/<clave>.json  y  evaluacion/calificar_<clave>.html"""
import json
from pathlib import Path

import httpx

from pasos.paso1_buscar import CLAVE, URL
from v3 import flujo, sesion
from v3.fuentes.openalex import armar_filtro

AQUI = Path(__file__).parent
FILTROS = {"modo": "cientifico", "tipo": "articulo"}


def total_api(consulta):
    """Cuántos resultados dice OpenAlex para la misma búsqueda (para validar conteos, como Polaris)."""
    p = {"search.title_and_abstract": consulta, "filter": armar_filtro(FILTROS), "per_page": 1, "select": "id"}
    return httpx.get(URL, params={**p, "api_key": CLAVE} if CLAVE else p, timeout=30).json()["meta"]["count"]


def armar(t):
    s = sesion.nueva({**FILTROS, "pregunta": t["consulta"]})
    flujo.enfoque({"id": s["id"], "sin_llm": True})   # el pozo no depende del LLM
    v = flujo.elegir({"id": s["id"], "general": True})
    s = sesion.abrir(s["id"])
    ids = [r["openalex_id"] for r in s["registros"]]
    tarjetas = [{**c, "openalex_id": ids[c["i"]], "resumen": s["registros"][c["i"]]["resumen"]} for c in v["tarjetas"]]
    pozo = {**t, "sesion": s["id"], "total_api": total_api(t["consulta"]), "recibidos": len(ids),
            "ordenes": {k: [ids[i] for i in orden] for k, orden in s["ordenes"].items()}, "tarjetas": tarjetas}
    (AQUI / "pozos" / f"{t['clave']}.json").write_text(json.dumps(pozo, ensure_ascii=False, indent=1), encoding="utf-8")
    plantilla = (AQUI / "calificar.html").read_text(encoding="utf-8")
    pagina = plantilla.replace("/*POZO*/null", json.dumps(pozo | {"ordenes": None}, ensure_ascii=False))
    (AQUI / f"calificar_{t['clave']}.html").write_text(pagina, encoding="utf-8")
    return t["clave"], len(tarjetas), pozo["total_api"]


if __name__ == "__main__":
    for t in json.loads((AQUI / "temas.json").read_text(encoding="utf-8")):
        print(*armar(t))

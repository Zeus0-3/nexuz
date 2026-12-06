"""Paso 1. Buscar artículos en OpenAlex y guardar una copia local (caché) para no pagar dos veces."""
import hashlib
import json
import os
from datetime import date

import httpx
from dotenv import load_dotenv

from pasos import RAIZ

load_dotenv(RAIZ / ".env")
CLAVE = os.getenv("OPENALEX_API_KEY", "")   # opcional; sin clave hay 0.10 USD diarios por red
CACHE = RAIZ / "datos" / "cache"
URL = "https://api.openalex.org/works"
CAMPOS = "id,doi,display_name,publication_year,authorships,primary_location,language,abstract_inverted_index"


def reconstruir_resumen(indice):
    """OpenAlex manda el resumen como {palabra: [posiciones]}. Se ordena por posición y se une."""
    if not indice:
        return ""
    pares = [(pos, palabra) for palabra, posiciones in indice.items() for pos in posiciones]
    return " ".join(palabra for pos, palabra in sorted(pares))


def convertir(obra, posicion):
    """Deja solo los campos que usa NexuZ."""
    lugar = obra.get("primary_location") or {}
    revista = lugar.get("source") or {}
    doi = (obra.get("doi") or "").replace("https://doi.org/", "").lower()
    return {
        "openalex_id": obra["id"],
        "doi": doi,
        "titulo": obra.get("display_name") or "",
        "autores": [a["author"]["display_name"] for a in obra.get("authorships", [])[:10]],
        "anio": obra.get("publication_year"),
        "fuente": revista.get("display_name"),
        "idioma": obra.get("language"),
        "enlace": lugar.get("landing_page_url") or (f"https://doi.org/{doi}" if doi else obra["id"]),
        "resumen": reconstruir_resumen(obra.get("abstract_inverted_index")),
        "posicion_openalex": posicion,   # 1 = el primero que dio OpenAlex
    }


def buscar(consulta, n=300):
    """Trae hasta n artículos con resumen, en páginas de 100. Si ya se buscó, lee la caché."""
    nombre = hashlib.sha1(f"{consulta}|{n}".encode("utf-8")).hexdigest()
    ruta = CACHE / f"{nombre}.json"
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))["registros"]

    registros = []
    for pagina in range(1, n // 100 + 1):
        parametros = {"search.title_and_abstract": consulta, "filter": "has_abstract:true",
                      "per_page": 100, "page": pagina, "select": CAMPOS}
        if CLAVE:
            parametros["api_key"] = CLAVE
        respuesta = httpx.get(URL, params=parametros, timeout=30)
        if respuesta.status_code != 200:
            raise SystemExit(f"OpenAlex respondió con el código {respuesta.status_code}. "
                             "Si es 429, se acabó el saldo del día.")
        obras = respuesta.json()["results"]
        inicio = len(registros)
        registros += [convertir(obra, inicio + i + 1) for i, obra in enumerate(obras)]
        if len(obras) < 100:   # ya no hay más páginas
            break

    CACHE.mkdir(parents=True, exist_ok=True)
    guardado = {"consulta": consulta, "fecha": date.today().isoformat(), "registros": registros}
    ruta.write_text(json.dumps(guardado, ensure_ascii=False), encoding="utf-8")
    return registros

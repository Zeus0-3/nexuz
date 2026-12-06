"""DOAB: libros de acceso abierto, metadatos CC0 [doc]. Sin clave [supuesto]. Apagada por defecto. Todo es verde.
Formato de metadata (lista de {key, value}, llaves dc.*) [supuesto]: confirmar con una respuesta real."""
from . import pedir

URL = "https://directory.doabooks.org/rest/search"


def convertir(item, posicion):
    meta = {}
    for m in item.get("metadata", []):
        meta.setdefault(m.get("key"), []).append(m.get("value"))
    uno = lambda k: (meta.get(k) or [None])[0]
    anio = (uno("dc.date.issued") or "")[:4]
    doi = (uno("oapen.identifier.doi") or "").lower()
    return {
        "openalex_id": None, "id": item.get("handle"), "doi": doi, "titulo": uno("dc.title") or item.get("name", ""),
        "autores": (meta.get("dc.contributor.author") or [])[:10], "anio": int(anio) if anio.isdigit() else None,
        "fuente": uno("publisher.name") or "DOAB", "idioma": uno("dc.language"),
        "enlace": f"https://directory.doabooks.org/handle/{item['handle']}" if item.get("handle") else None,
        "resumen": uno("dc.description.abstract") or "", "tipo": "book", "acceso_abierto": True,
        "posicion": posicion, "procedencia": "doab",
    }


def buscar(consulta, filtros, n=100):
    if filtros.get("tipo") in ("articulo", "tesis"):   # DOAB solo tiene libros
        return []
    datos = pedir("doab", URL, {"query": consulta, "expand": "metadata", "limit": n},
                  cabeceras={"Accept": "application/json"})
    return [convertir(x, i + 1) for i, x in enumerate(datos if isinstance(datos, list) else [])]

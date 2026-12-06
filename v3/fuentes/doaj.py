"""DOAJ: artículos de acceso abierto, sin clave, metadatos CC0 [doc]. Apagada por defecto. Todo es verde.
Llaves del JSON (bibjson) [supuesto]: confirmar con una respuesta real."""
from urllib.parse import quote

from . import pedir

URL = "https://doaj.org/api/search/articles/"


def convertir(item, posicion):
    b = item.get("bibjson", {})
    doi = next((i.get("id", "") for i in b.get("identifier", []) if i.get("type") == "doi"), "").lower()
    enlace = next((l.get("url") for l in b.get("link", [])), None) or (f"https://doi.org/{doi}" if doi else None)
    return {
        "openalex_id": None, "id": item.get("id"), "doi": doi, "titulo": b.get("title", ""),
        "autores": [a.get("name") for a in b.get("author", [])[:10]],
        "anio": int(b["year"]) if str(b.get("year", "")).isdigit() else None,
        "fuente": b.get("journal", {}).get("title"), "idioma": (b.get("journal", {}).get("language") or [None])[0],
        "enlace": enlace, "resumen": b.get("abstract", ""), "tipo": "article", "acceso_abierto": True,
        "posicion": posicion, "procedencia": "doaj",
    }


def buscar(consulta, filtros, n=100):
    if filtros.get("tipo") in ("libro", "tesis"):   # DOAJ solo tiene artículos
        return []
    datos = pedir("doaj", URL + quote(consulta), {"pageSize": min(n, 100)})
    return [convertir(x, i + 1) for i, x in enumerate(datos.get("results", []))]

"""Semantic Scholar: artículos con resumen, sin correo y clave opcional [doc].
Licencia: uso no comercial, de investigación o educativo; todo enlace debe volver a Semantic Scholar
con utm_source=api [doc: https://api.semanticscholar.org/license/]. Apagada por defecto."""
import os

from . import pedir

URL = "https://api.semanticscholar.org/graph/v1/paper/search"
CAMPOS = "title,abstract,year,authors,venue,externalIds,isOpenAccess,publicationTypes,url"


def convertir(p, posicion):
    doi = ((p.get("externalIds") or {}).get("DOI") or "").lower()
    return {
        "openalex_id": None, "id": p.get("paperId"), "doi": doi, "titulo": p.get("title") or "",
        "autores": [a.get("name") for a in (p.get("authors") or [])[:10]],
        "anio": p.get("year"), "fuente": p.get("venue") or None, "idioma": None,
        "enlace": (p.get("url") or "") + "?utm_source=api",   # atribución obligatoria
        "resumen": p.get("abstract") or "", "tipo": ((p.get("publicationTypes") or ["article"])[0]).lower(),
        "acceso_abierto": bool(p.get("isOpenAccess")), "posicion": posicion, "procedencia": "semanticscholar",
    }


def buscar(consulta, filtros, n=100):
    parametros = {"query": consulta, "limit": min(n, 100), "fields": CAMPOS}
    if filtros.get("desde") or filtros.get("hasta"):
        parametros["year"] = f"{filtros.get('desde') or ''}-{filtros.get('hasta') or ''}"
    if filtros.get("tipo") == "libro":
        parametros["publicationTypes"] = "Book"
    clave = os.getenv("SEMANTIC_SCHOLAR_API_KEY")   # opcional; no entra en la caché
    datos = pedir("s2", URL, parametros, cabeceras={"x-api-key": clave} if clave else None)
    return [convertir(p, i + 1) for i, p in enumerate(datos.get("data", []))]

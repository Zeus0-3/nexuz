"""OpenAlex: fuente principal (abierta y de pago, la marca la da open_access.is_oa)."""
from pasos.paso1_buscar import CLAVE, URL, reconstruir_resumen

from . import pedir

CAMPOS = "id,doi,display_name,publication_year,authorships,primary_location,language,abstract_inverted_index,type,open_access"
TIPOS = {"articulo": "article|review", "libro": "book|book-chapter", "tesis": "dissertation"}


def armar_filtro(f):
    """Filtro de OpenAlex. A los libros no se les exige resumen (muchos no lo traen)."""
    partes = [] if f.get("tipo") == "libro" else ["has_abstract:true"]
    if f.get("desde"):
        partes.append(f"from_publication_date:{f['desde']}-01-01")
    if f.get("hasta"):
        partes.append(f"to_publication_date:{f['hasta']}-12-31")
    if f.get("idioma"):
        partes.append(f"language:{f['idioma']}")
    if f.get("pais"):
        partes.append(f"authorships.institutions.country_code:{f['pais']}")
    if f.get("abierto"):
        partes.append("open_access.is_oa:true")
    tipo = TIPOS.get(f.get("tipo")) or f.get("tipo_intencion")   # manda el tipo elegido por el usuario
    if tipo:
        partes.append(f"type:{tipo}")
    return ",".join(partes)


def convertir(obra, posicion):
    lugar = obra.get("primary_location") or {}
    doi = (obra.get("doi") or "").replace("https://doi.org/", "").lower()
    return {
        "openalex_id": obra["id"], "doi": doi, "titulo": obra.get("display_name") or "",
        "autores": [a["author"]["display_name"] for a in obra.get("authorships", [])[:10]],
        "anio": obra.get("publication_year"), "fuente": (lugar.get("source") or {}).get("display_name"),
        "idioma": obra.get("language"),
        "enlace": lugar.get("landing_page_url") or (f"https://doi.org/{doi}" if doi else obra["id"]),
        "resumen": reconstruir_resumen(obra.get("abstract_inverted_index")),
        "tipo": obra.get("type"), "acceso_abierto": bool((obra.get("open_access") or {}).get("is_oa")),
        "posicion_openalex": posicion, "procedencia": "openalex",
    }


def buscar(consulta, filtros, n=100):
    parametros = {"search.title_and_abstract": consulta, "filter": armar_filtro(filtros),
                  "per_page": n, "select": CAMPOS}
    if filtros.get("sort"):
        parametros["sort"] = filtros["sort"]
    datos = pedir("openalex", URL, parametros, {"api_key": CLAVE} if CLAVE else None)
    return [convertir(o, i + 1) for i, o in enumerate(datos.get("results", []))]

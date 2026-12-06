"""Web of Science Starter. Sin resumen ni acceso abierto: solo metadatos. [doc] swagger."""
import httpx

from .base import clave, registro

URL = "https://api.clarivate.com/apis/wos-starter/v1/documents"
NOMBRE = "WOS_API_KEY"


def buscar(consulta, n=25):
    llave = clave(NOMBRE)
    if not llave:
        return []
    r = httpx.get(URL, params={"q": f"TS=({consulta})", "limit": min(n, 50)},
                  headers={"X-ApiKey": llave}, timeout=30)
    r.raise_for_status()
    return [registro("Web of Science", d.get("title"), (d.get("source") or {}).get("publishYear"),
                     (d.get("identifiers") or {}).get("doi"),
                     tipo=", ".join(d.get("types") or []), guardar=False, para_ia=False)
            for d in r.json().get("hits", [])]

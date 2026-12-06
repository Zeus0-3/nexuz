"""ScienceDirect (Elsevier). Requiere suscripción de tu institución. [doc] dev.elsevier.com"""
import httpx

from .base import clave, registro

URL = "https://api.elsevier.com/content/search/sciencedirect"
NOMBRE = "ELSEVIER_API_KEY"


def buscar(consulta, n=25):
    llave = clave(NOMBRE)
    if not llave:
        return []
    cabeceras = {"X-ELS-APIKey": llave, "Accept": "application/json"}
    if clave("ELSEVIER_INSTTOKEN"):
        cabeceras["X-ELS-Insttoken"] = clave("ELSEVIER_INSTTOKEN")
    cuerpo = {"qs": consulta[:250], "display": {"show": min(n, 100)}}   # qs máx 250 [doc]
    r = httpx.put(URL, json=cuerpo, headers=cabeceras, timeout=30)
    r.raise_for_status()
    return [registro("ScienceDirect", d.get("title"), (d.get("publicationDate") or "")[:4] or None,
                     d.get("doi"), d.get("uri"), abierto=d.get("openAccess") is True)
            for d in r.json().get("results", [])]

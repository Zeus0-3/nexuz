"""Springer Nature Meta API v2. Uso personal y no comercial. [supuesto] campos sin probar."""
import httpx

from .base import clave, registro

URL = "https://api.springernature.com/meta/v2/json"
NOMBRE = "SPRINGER_API_KEY"


def buscar(consulta, n=25):
    llave = clave(NOMBRE)
    if not llave:
        return []
    r = httpx.get(URL, params={"q": consulta, "p": n, "api_key": llave}, timeout=30)
    r.raise_for_status()
    salida = []
    for d in r.json().get("records", []):
        enlace = next((u["value"] for u in d.get("url", []) if u.get("format") == "html"), "")
        salida.append(registro("Springer Nature", d.get("title"), (d.get("publicationDate") or "")[:4] or None,
                               d.get("doi"), enlace, d.get("abstract"), d.get("contentType"),
                               abierto=str(d.get("openAccess")).lower() == "true", guardar=False))
    return salida

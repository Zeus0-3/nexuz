"""IEEE Xplore. Solo clientes IEEE. Términos: enlace a Xplore, sin caché, sin IA. [supuesto] campos."""
import httpx

from .base import clave, registro

URL = "https://ieeexploreapi.ieee.org/api/v1/search/articles"
NOMBRE = "IEEE_API_KEY"


def buscar(consulta, n=25):
    llave = clave(NOMBRE)
    if not llave:
        return []
    r = httpx.get(URL, params={"querytext": consulta, "max_records": n, "apikey": llave}, timeout=30)
    r.raise_for_status()
    return [registro("IEEE Xplore", d.get("title"), d.get("publication_year"), d.get("doi"),
                     d.get("html_url") or d.get("pdf_url"), d.get("abstract"), d.get("content_type"),
                     abierto="open" in str(d.get("access_type", "")).lower(),
                     guardar=False, para_ia=False)   # cláusula de IA de IEEE [doc]
            for d in r.json().get("articles", [])]

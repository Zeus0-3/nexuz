"""Fuentes de búsqueda. Cada una tiene buscar(consulta, filtros, n) y devuelve registros con las mismas llaves."""
import hashlib
import json

import httpx

from pasos.paso1_buscar import CACHE


class SinSaldo(RuntimeError):
    """La fuente respondió 429: se acabó la cuota. No se reintenta."""


def pedir(nombre, url, parametros, secreto=None, cabeceras=None):
    """GET con caché en datos/cache. La clave (secreto) no entra en el hash; las respuestas vacías no se guardan."""
    hash_ = hashlib.sha1(json.dumps([nombre, url, parametros], sort_keys=True).encode()).hexdigest()
    ruta = CACHE / f"{nombre}_{hash_}.json"
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))
    r = httpx.get(url, params={**parametros, **(secreto or {})}, headers=cabeceras, timeout=30)
    if r.status_code == 429:
        raise SinSaldo(f"{nombre}: se acabó la cuota de hoy (429). Intenta más tarde o usa la caché.")
    r.raise_for_status()
    datos = r.json()
    if datos:
        CACHE.mkdir(parents=True, exist_ok=True)
        ruta.write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
    return datos

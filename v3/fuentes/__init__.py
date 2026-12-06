"""Fuentes de búsqueda. Cada una tiene buscar(consulta, filtros, n) y devuelve registros con las mismas llaves."""
import csv
import hashlib
import json
from datetime import datetime

import httpx

from pasos import RAIZ
from pasos.paso1_buscar import CACHE

REGISTRO = RAIZ / "datos" / "registro.csv"


class SinSaldo(RuntimeError):
    """La fuente respondió 429: se acabó la cuota. No se reintenta."""


def anotar(nombre, parametros, total, estado):
    """Bitácora de búsquedas (idea de Polaris): fecha, fuente, consulta, total y estado."""
    nueva = not REGISTRO.exists()
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    with REGISTRO.open("a", encoding="utf-8", newline="") as f:
        if nueva:
            csv.writer(f).writerow(["fecha", "fuente", "consulta", "total", "estado"])
        consulta = json.dumps(parametros, ensure_ascii=False)
        csv.writer(f).writerow([datetime.now().isoformat(timespec="seconds"), nombre, consulta, total, estado])


def pedir(nombre, url, parametros, secreto=None, cabeceras=None):
    """GET con caché en datos/cache. La clave (secreto) no entra en el hash; las respuestas vacías no se guardan."""
    hash_ = hashlib.sha1(json.dumps([nombre, url, parametros], sort_keys=True).encode()).hexdigest()
    ruta = CACHE / f"{nombre}_{hash_}.json"
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))
    r = httpx.get(url, params={**parametros, **(secreto or {})}, headers=cabeceras, timeout=30)
    if r.status_code == 429:
        anotar(nombre, parametros, "", "sin_saldo")
        raise SinSaldo(f"{nombre}: se acabó la cuota de hoy (429). Intenta más tarde o usa la caché.")
    r.raise_for_status()
    datos = r.json()
    total = datos.get("meta", {}).get("count", "") if isinstance(datos, dict) else len(datos)
    anotar(nombre, parametros, total, "ok")
    if datos:
        CACHE.mkdir(parents=True, exist_ok=True)
        ruta.write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
    return datos

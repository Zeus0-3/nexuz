"""v3, parte 1. Busca en OpenAlex con los filtros del paso 1 y guarda la sesión."""
import json
from datetime import datetime

from pasos import RAIZ
from v3 import fuentes
from v3.fuentes import doab, doaj, openalex, pago, semanticscholar, unpaywall  # noqa: F401  (se cargan para getattr)

SESIONES = RAIZ / "datos" / "sesiones"
# Lo que cambia cada intención en la búsqueda. Las demás solo reordenan en la parte 2.
INTENCIONES = {"ya_lo_hizo": {"sort": "cited_by_count:desc"}, "como_lo_hicieron": {"tipo": "article|review"}}


def buscar(s, n=100):
    """Busca en OpenAlex (y en DOAB/DOAJ si el usuario las encendió). Usa la caché de datos/cache."""
    intencion = INTENCIONES.get(s.get("intencion"), {})
    f = {**s, "tipo_intencion": intencion.get("tipo"), "sort": intencion.get("sort")}
    registros = fuentes.openalex.buscar(s["pregunta"], f, n)
    for nombre in s.get("fuentes_extra", []):   # apagadas por defecto
        try:   # si una fuente falla, las demás siguen
            registros += getattr(fuentes, nombre).buscar(s["pregunta"], f, n)
        except Exception as error:
            s.setdefault("avisos_fuentes", []).append(f"{nombre} no respondió: {type(error).__name__}")
    return unpaywall.corregir_acceso(registros)   # solo actúa si hay UNPAYWALL_EMAIL en .env


def nueva(s):
    """Busca y guarda la sesión en datos/sesiones/ para el historial."""
    s["registros"] = buscar(s)
    s["pago"], s["avisos"] = pago.buscar(s["pregunta"])   # [] si no hay claves en .env
    s["avisos"] += s.pop("avisos_fuentes", [])
    s["paso"] = "buscado"
    s["id"] = datetime.now().strftime("%Y%m%d-%H%M%S")
    s["fecha"] = datetime.now().strftime("%d/%m/%Y %H:%M")
    return guardar(s)


def guardar(s):
    """Escribe la sesión tal como va (así se puede retomar en cualquier paso)."""
    SESIONES.mkdir(parents=True, exist_ok=True)
    (SESIONES / f"{s['id']}.json").write_text(json.dumps(s, ensure_ascii=False), encoding="utf-8")
    return s


def historial():
    """Lista de sesiones guardadas, la más nueva primero (sin los registros)."""
    todas = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(SESIONES.glob("*.json"), reverse=True)]
    return [{k: v for k, v in s.items() if k in ("id", "fecha", "modo", "pregunta", "paso")} for s in todas]


def abrir(id_sesion):
    return json.loads((SESIONES / f"{id_sesion}.json").read_text(encoding="utf-8"))

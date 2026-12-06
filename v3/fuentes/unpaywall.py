"""Unpaywall: dice por DOI si un documento es de acceso abierto (verde) o no (morado).
Pide un correo en cada consulta, así que solo se enciende si el usuario pone el suyo en .env
(UNPAYWALL_EMAIL). Sin correo no hace nada y nunca se manda un dato personal sin permiso."""
import os

from . import pedir

URL = "https://api.unpaywall.org/v2/"
MAXIMO = 20   # solo los dudosos de la lista, para no saturar el servicio


def corregir_acceso(registros):
    """Revisa los registros marcados como de pago que tienen DOI y corrige su color si Unpaywall dice que son abiertos."""
    correo = os.getenv("UNPAYWALL_EMAIL")
    if not correo:
        return registros
    dudosos = [r for r in registros if r.get("doi") and not r.get("acceso_abierto")][:MAXIMO]
    for r in dudosos:
        try:
            datos = pedir("unpaywall", URL + r["doi"], {}, secreto={"email": correo})
            r["acceso_abierto"] = bool(datos.get("is_oa"))
        except Exception:   # si falla, el registro conserva su color
            pass
    return registros

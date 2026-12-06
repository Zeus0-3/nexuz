"""Piezas comunes de los conectores de pago. Todos apagados sin clave."""
import os
from pathlib import Path

from dotenv import dotenv_values

ENV = Path(__file__).resolve().parents[3] / ".env"


def clave(nombre):
    """Lee la clave del usuario en .env (o del entorno). Vacía = apagado."""
    valores = dotenv_values(ENV) if ENV.exists() else {}
    return (valores.get(nombre) or os.environ.get(nombre) or "").strip()


def registro(proveedor, titulo, anio=None, doi="", enlace="", resumen="",
             tipo=None, abierto=False, fuente=None, guardar=True, para_ia=True):
    """Misma forma que los registros de OpenAlex, más la marca de acceso."""
    doi = (doi or "").replace("https://doi.org/", "").lower()
    return {
        "openalex_id": None, "doi": doi, "titulo": titulo or "", "autores": [],
        "anio": anio, "fuente": fuente or proveedor, "idioma": None,
        "enlace": enlace or (f"https://doi.org/{doi}" if doi else ""),
        "resumen": resumen or "", "tipo": tipo,
        "acceso_abierto": bool(abierto),
        "etiqueta": "abierto" if abierto else "pago",   # verde / morado
        "proveedor": proveedor,
        "guardar": guardar,   # False = no ir a datos/cache (términos)
        "para_ia": para_ia,   # False = no entra a TF-IDF/K-means/LLM
    }

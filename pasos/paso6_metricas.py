"""Paso 6. Comparar tres formas de ordenar los mismos artículos y medir cuál pone arriba los relevantes."""
import random
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import ndcg_score

from pasos import RAIZ

ETIQUETAS = RAIZ / "datos" / "etiquetas"


def ordenes(por_que, similitud):
    """Índices del mejor al peor. Los registros vienen en el orden de OpenAlex y sorted()
    respeta ese orden en los empates.
    palabras_clave: cuántas palabras de la consulta tiene (como buscar con Ctrl+F)."""
    n = len(similitud)
    return {"palabras_clave": sorted(range(n), key=lambda i: -len(por_que[i])),
            "openalex": list(range(n)),
            "nexuz": sorted(range(n), key=lambda i: -similitud[i])}


def guardar_pozo(r, nombre, k=10):
    """Junta el top 10 de los tres órdenes y lo revuelve (semilla 42) en un CSV, para poner
    1 o 0 en la columna relevante sin saber qué sistema trajo cada artículo."""
    ruta = ETIQUETAS / f"{nombre}.csv"
    if ruta.exists():   # ya puede tener etiquetas: no se toca
        return ruta
    indices = sorted({i for orden in r["orden"].values() for i in orden[:k]})
    random.Random(42).shuffle(indices)
    filas = [{"base": r["base"], "terminos": ";".join(r["terminos"]),
              "openalex_id": r["registros"][i]["openalex_id"], "titulo": r["registros"][i]["titulo"],
              "enlace": r["registros"][i]["enlace"], "relevante": ""} for i in indices]
    ETIQUETAS.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(filas).to_csv(ruta, index=False, encoding="utf-8-sig")   # utf-8-sig: Excel ve los acentos
    return ruta


def guardar_etiqueta(pozo, openalex_id=None, relevante=None):
    """Escribe 1 o 0 en el CSV del pozo (lo llama el botón Sí/No) y devuelve todas las
    etiquetas en el orden del CSV. Sin openalex_id solo las lee."""
    ruta = ETIQUETAS / Path(pozo).name
    tabla = pd.read_csv(ruta, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    if openalex_id:
        tabla.loc[tabla["openalex_id"] == openalex_id, "relevante"] = str(relevante)
        tabla.to_csv(ruta, index=False, encoding="utf-8-sig")
    return dict(zip(tabla["openalex_id"], tabla["relevante"]))


def p_en_10(orden, relevantes):
    """Fracción de los primeros 10 que son relevantes. Lo no etiquetado cuenta como 0."""
    return sum(relevantes.get(i, 0) for i in orden[:10]) / 10


def ndcg_en_10(orden, relevantes):
    """nDCG@10: premia más un relevante en el lugar 1 que en el 10, y lo compara con el orden ideal."""
    n = len(orden)
    verdad = np.zeros(n)
    verdad[list(relevantes)] = list(relevantes.values())
    puntaje = np.zeros(n)
    puntaje[orden] = np.arange(n, 0, -1)   # el primero del orden recibe el puntaje más alto
    return float(ndcg_score([verdad], [puntaje], k=10))

"""Evalúa NexuZ con las etiquetas Sí/No (1 o 0) guardadas en datos/etiquetas/*.csv.

Uso:  python evaluar.py      (o el botón "Calcular evaluación" de la página)
Escribe resultados/metricas.csv (P@10 y nDCG@10 de los tres sistemas) y resultados/clasificador.csv.
"""
import pandas as pd

from nexuz import analizar
from pasos.paso2_limpiar import texto
from pasos.paso5_pagina import RESULTADOS
from pasos.paso6_metricas import ETIQUETAS, ndcg_en_10, p_en_10
from pasos.paso7_clasificador import entrenar


def evaluar():
    """Recorre las consultas etiquetadas (desde la caché, sin red) y devuelve las tablas."""
    filas, textos, y = [], [], []
    for archivo in sorted(ETIQUETAS.glob("*.csv")):
        tabla = pd.read_csv(archivo, dtype=str, keep_default_na=False, encoding="utf-8-sig")
        tabla = tabla[tabla["relevante"].isin(["0", "1"])]
        if tabla.empty:
            continue
        terminos = tabla["terminos"].iloc[0]
        r = analizar(tabla["base"].iloc[0], terminos.split(";") if terminos else [])
        posicion = {reg["openalex_id"]: i for i, reg in enumerate(r["registros"])}
        relevantes = {posicion[a]: int(v) for a, v in zip(tabla["openalex_id"], tabla["relevante"]) if a in posicion}
        for sistema, orden in r["orden"].items():
            filas.append({"consulta": r["consulta"], "sistema": sistema, "juzgados": len(relevantes),
                          "p10": p_en_10(orden, relevantes), "ndcg10": round(ndcg_en_10(orden, relevantes), 3)})
        textos += [texto(r["registros"][i]) for i in relevantes]
        y += list(relevantes.values())

    if not filas:
        raise SystemExit("Todavía no hay etiquetas. Marca Sí o No en la sección Evaluación.")
    RESULTADOS.mkdir(exist_ok=True)
    metricas = pd.DataFrame(filas)
    metricas.to_csv(RESULTADOS / "metricas.csv", index=False)
    resultado = {"Por consulta": metricas,
                 "Promedio por sistema": metricas.groupby("sistema")[["p10", "ndcg10"]].mean().round(3)}

    if len(y) < 10 or min(y.count(0), y.count(1)) < 3:
        resultado["Clasificador"] = "Necesita al menos 10 etiquetas y 3 de cada clase."
    else:
        resumen, si, no = entrenar(textos, y)
        resumen.to_csv(RESULTADOS / "clasificador.csv")
        resultado["Clasificador (media ± desviación en validación cruzada)"] = resumen
        resultado["Términos que empujan a relevante"] = ", ".join(si)
        resultado["Términos que empujan a no relevante"] = ", ".join(no)
    return resultado


if __name__ == "__main__":
    for titulo, valor in evaluar().items():
        print(f"\n{titulo}:\n{valor}")

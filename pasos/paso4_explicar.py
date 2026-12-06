"""Paso 4. Por qué apareció cada artículo: similitud coseno con la consulta, palabra por palabra."""
import numpy as np
import pandas as pd


def explicar(X, Xg, vec, terminos, km):
    """La consulta se vuelve un vector con el idf de sus palabras y se normaliza.
    Como los renglones de X también miden 1, el coseno es el producto punto, y cada
    sumando (peso en el artículo × peso en la consulta) es el aporte de una palabra."""
    columnas = [vec.vocabulary_[t] for t in terminos]
    q = np.zeros(X.shape[1])
    q[columnas] = vec.idf_[columnas]
    q = q / np.linalg.norm(q)

    aportes = X.multiply(q).tocsr()
    aportes.eliminate_zeros()   # quedan solo las palabras que el artículo comparte con la consulta
    similitud = np.asarray(aportes.sum(axis=1)).ravel()
    nombres = vec.get_feature_names_out()
    por_que = [{str(nombres[j]): round(float(v), 3) for j, v in zip(fila.indices, fila.data)}
               for fila in aportes]

    # Puesto dentro de su grupo: 1 = el más cercano al centroide (el más típico).
    distancia = km.transform(Xg).min(axis=1)
    puesto_grupo = pd.Series(distancia).groupby(km.labels_).rank(method="first").astype(int)
    return similitud, por_que, list(puesto_grupo)

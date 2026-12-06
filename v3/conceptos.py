"""Mapa de conceptos: nodos = terminos TF-IDF, nexos = documentos que comparten."""
import numpy as np


def grafo(X, vec, dejados, grupos, consulta, n_max=40):
    """X: matriz TF-IDF; dejados: indices de documentos que quedan; grupos: grupo de cada dejado.
    Devuelve {nodos, nexos} para vis-network. Nodo 0 = la consulta."""
    sub = (X[dejados] > 0).astype(int).tocsc()          # 1 si el documento tiene el termino
    cuenta = np.asarray(sub.sum(axis=0)).ravel()           # en cuantos documentos sale
    mejores = [j for j in np.argsort(-cuenta)[:n_max] if cuenta[j] > 0]
    nombres = vec.get_feature_names_out()
    grupos = np.asarray(grupos)
    nodos = [{"id": 0, "label": consulta, "tamano": len(dejados), "grupo": -1}]
    for i, j in enumerate(mejores, 1):
        filas = sub[:, j].nonzero()[0]
        grupo = int(np.bincount(grupos[filas]).argmax())   # grupo donde mas aparece
        nodos.append({"id": i, "label": nombres[j], "tamano": int(cuenta[j]), "grupo": grupo})
    # Nexo a la consulta: mas corto cuanto mas frecuente el termino.
    nexos = [{"desde": 0, "hasta": n["id"], "juntos": n["tamano"]} for n in nodos[1:]]
    juntos = (sub[:, mejores].T @ sub[:, mejores]).toarray()  # documentos en comun
    for a in range(len(mejores)):
        for b in range(a + 1, len(mejores)):
            if juntos[a, b] >= 2:
                nexos.append({"desde": a + 1, "hasta": b + 1, "juntos": int(juntos[a, b])})
    return {"nodos": nodos, "nexos": nexos}

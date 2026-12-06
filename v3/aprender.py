"""Aprender de las tarjetas que Zeus deja o tira: Rocchio, MMR y pozo para medir."""
import numpy as np

from pasos.paso6_metricas import guardar_pozo, ordenes


def _media(X, filas):
    """Promedio de las filas pedidas (ceros si no hay ninguna)."""
    X = np.asarray(X.todense() if hasattr(X, "todense") else X, dtype=float)
    return X[filas].mean(axis=0) if len(filas) else np.zeros(X.shape[1])


def rocchio(q, X, dejados, tirados, alfa=1, beta=0.75, gamma=0.15):
    """Nueva consulta = alfa*q + beta*media(dejados) - gamma*media(tirados); sin negativos."""
    nueva = alfa * np.asarray(q, dtype=float) + beta * _media(X, dejados) - gamma * _media(X, tirados)
    return np.clip(nueva, 0, None)


def mmr(similitud, X, n, lambda_=0.7):
    """Elige n indices: parecidos a la consulta pero distintos entre si (coseno)."""
    X = np.asarray(X.todense() if hasattr(X, "todense") else X, dtype=float)
    normas = np.linalg.norm(X, axis=1, keepdims=True)
    U = X / np.where(normas == 0, 1, normas)
    entre = U @ U.T   # similitud coseno entre documentos
    elegidos, resto = [], list(range(len(similitud)))
    while resto and len(elegidos) < n:
        puntaje = [lambda_ * similitud[i] - (1 - lambda_) * max((entre[i][j] for j in elegidos), default=0)
                   for i in resto]
        elegidos.append(resto.pop(int(np.argmax(puntaje))))
    return elegidos


def aviso_ronda(X, vec, dejados, tirados, k=5):
    """Terminos que mas separan lo dejado de lo tirado (media dejados - media tirados)."""
    diferencia = _media(X, dejados) - _media(X, tirados)
    nombres = vec.get_feature_names_out()
    orden = np.argsort(-diferencia)
    return {"suben": [nombres[i] for i in orden[:k] if diferencia[i] > 0],
            "bajan": [nombres[i] for i in orden[::-1][:k] if diferencia[i] < 0]}


def pozo_tarjetas(registros, similitud, por_que, terminos, base, nombre):
    """Arma el pozo ciego de paso6 (top 10 de tres ordenes) para etiquetar 1/0."""
    r = {"registros": registros, "terminos": terminos, "base": base,
         "orden": ordenes(por_que, similitud)}
    return guardar_pozo(r, nombre)

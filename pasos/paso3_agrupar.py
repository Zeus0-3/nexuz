"""Paso 3. Agrupar con K-means, elegir k con la silhouette y nombrar cada grupo."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import normalize


def terminos_consulta(vec, consulta):
    """Palabras de la consulta que están en el vocabulario, también en plural o singular
    (OpenAlex trae "agrivoltaics" aunque busques "agrivoltaic")."""
    terminos = []
    for p in vec.build_analyzer()(consulta):
        for v in [p, p + "s", p + "es", p.removesuffix("s"), p.removesuffix("es")]:
            if v in vec.vocabulary_ and v not in terminos:
                terminos.append(v)
    return terminos


def sin_consulta(X, vec, terminos):
    """Copia de X con las columnas de la consulta en cero. Casi todos los artículos las
    tienen, así que no ayudan a separarlos. Luego cada renglón vuelve a medir 1."""
    mascara = np.ones(X.shape[1])
    mascara[[vec.vocabulary_[t] for t in terminos]] = 0
    return normalize(X.multiply(mascara).tocsr())


def elegir_k(Xg, k_min=3, k_max=6, tam_min=5):
    """Prueba k de 3 a 6 y se queda con la mayor silhouette sin grupos de menos de 5 artículos."""
    tabla, modelos = [], {}
    for k in range(k_min, k_max + 1):
        km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(Xg)
        modelos[k] = km
        tabla.append({"k": k,
                      "silhouette": float(silhouette_score(Xg, km.labels_, metric="cosine")),
                      "inercia": float(km.inertia_),
                      "grupo_mas_chico": int(np.bincount(km.labels_).min())})
    validos = [f for f in tabla if f["grupo_mas_chico"] >= tam_min] or tabla
    mejor = max(validos, key=lambda f: f["silhouette"])
    return modelos[mejor["k"]], tabla


def nombrar_grupos(km, Xg, vec, terminos, n=5):
    """Los n términos que el grupo tiene más que el promedio, sin palabras de la consulta."""
    nombres = vec.get_feature_names_out()
    media = np.asarray(Xg.mean(axis=0)).ravel()
    palabras_consulta = set(" ".join(terminos).split())
    etiquetas = []
    for centro in km.cluster_centers_:
        orden = np.argsort(media - centro)   # primero lo que más supera al promedio
        buenos = [str(nombres[j]) for j in orden[:50] if not set(nombres[j].split()) & palabras_consulta]
        etiquetas.append(buenos[:n])
    return etiquetas


def mapa_2d(Xg):
    """Dos coordenadas por artículo para dibujarlo. Es como el PCA de clase, pero acepta
    matrices dispersas. Al pasar a 2 dimensiones se pierde información."""
    return TruncatedSVD(n_components=2, random_state=42).fit_transform(Xg)

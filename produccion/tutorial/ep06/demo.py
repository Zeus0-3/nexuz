r"""Demo del episodio 06: agrupar con K-means, silhouette y mapa 2D, con la caché de geotermia. Sin red.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep06\demo.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

from pasos import paso2_limpiar as p2, paso3_agrupar as p3
from v3 import sesion

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'
registros = sesion.buscar({"pregunta": CONSULTA, "intencion": "como_lo_hicieron"})   # lee la caché
unicos = p2.quitar_repetidos(registros)
vec, X = p2.vectorizar([p2.texto(r) for r in unicos])
print("Matriz de TF-IDF (artículos, términos):", X.shape)

print("\n== 1. Palabras de la consulta que están en el vocabulario ==")
terminos = p3.terminos_consulta(vec, CONSULTA)
print(terminos)
col = vec.vocabulary_[terminos[0]]
print("artículos que contienen '%s': %d de %d" % (terminos[0], X[:, col].nnz, X.shape[0]))

print("\n== 2. Quitar esas columnas ==")
Xg = p3.sin_consulta(X, vec, terminos)
print("peso de '%s' antes: %.3f | después: %.3f" % (terminos[0], X[0, col], Xg[0, col]))
print("norma del primer renglón después:", round(float((Xg[0].multiply(Xg[0])).sum() ** 0.5), 4))

print("\n== 3. Elegir k con la silhouette ==")
km, tabla = p3.elegir_k(Xg)
print("k   silhouette   inercia   grupo más chico")
for f in tabla:
    print("%d   %.4f       %.2f     %d" % (f["k"], f["silhouette"], f["inercia"], f["grupo_mas_chico"]))
print("k elegido:", len(km.cluster_centers_))

print("\n== 4. Tamaño y nombre de cada grupo ==")
etiquetas = p3.nombrar_grupos(km, Xg, vec, terminos)
tamanos = np.bincount(km.labels_)
for g, palabras in enumerate(etiquetas):
    print("grupo %d (%d artículos): %s" % (g, tamanos[g], ", ".join(palabras)))
    print("   ejemplo:", [r for r, l in zip(unicos, km.labels_) if l == g][0]["titulo"][:70])

print("\n== 5. Mapa 2D: coordenadas de los primeros 5 artículos ==")
puntos = p3.mapa_2d(Xg)
print("forma:", puntos.shape)
for (x, y), l, r in list(zip(puntos, km.labels_, unicos))[:5]:
    print("(%6.3f, %6.3f) grupo %d  %s" % (x, y, l, r["titulo"][:50]))

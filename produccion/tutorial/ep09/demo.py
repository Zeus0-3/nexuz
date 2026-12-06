r"""Demo del episodio 09: Rocchio y aviso de ronda. Sin red: usa solo la caché de la consulta de geotermia.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep09\demo.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

import httpx
import numpy as np

from pasos import paso2_limpiar as p2
from v3 import aprender, sesion


def sin_internet(*args, **kwargs):
    raise RuntimeError("este demo no debe salir a internet")


httpx.get = sin_internet   # si algo intentara salir a internet, el demo se detiene

print("== 1. Vectores de 3 números, a mano ==")
X = np.array([[1, 0, 0], [0, 1, 0], [0.9, 0.1, 0], [0, 0, 1.0]])
q = np.array([1, 0, 0])
print("media de las filas 0 y 2:", aprender._media(X, [0, 2]))
print("media de ninguna fila:   ", aprender._media(X, []))
print("rocchio, deja la fila 1 y tira la 3:", aprender.rocchio(q, X, [1], [3]))
print("(sin clip habría salido [1, 0.75, -0.15]; el -0.15 se convierte en 0)")

print("\n== 2. Con los artículos reales de geotermia (caché) ==")
CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'
registros = p2.quitar_repetidos(sesion.buscar({"pregunta": CONSULTA, "intencion": "como_lo_hicieron"}))
vec, X = p2.vectorizar([p2.texto(r) for r in registros])
nombres = vec.get_feature_names_out()
print("artículos:", len(registros), "| términos:", len(nombres))

# Simulamos a una persona: deja los 3 artículos con "simulation" más fuerte y tira los 3 con "soil" más débil
col_sim, col_suelo = vec.vocabulary_["simulation"], vec.vocabulary_["soil"]
dejados = [int(i) for i in np.argsort(-X[:, col_sim].toarray().ravel())[:3]]
tirados = [int(i) for i in np.argsort(X[:, col_suelo].toarray().ravel())[:3]]
print("dejados (simulados):", dejados)
for i in dejados:
    print("   -", registros[i]["titulo"][:80])
print("tirados (simulados):", tirados)

q0 = vec.transform(["earth air heat exchanger"]).toarray()[0]
q1 = aprender.rocchio(q0, X, dejados, tirados)


def mejores(v, k=6):
    return [(nombres[i], round(float(v[i]), 3)) for i in np.argsort(-v)[:k]]


print("\nconsulta original, mejores términos:", mejores(q0))
print("consulta nueva,    mejores términos:", mejores(q1))
print("¿algún negativo en la consulta nueva?", bool((q1 < 0).any()))

print("\n== 3. El aviso de ronda ==")
aviso = aprender.aviso_ronda(X, vec, dejados, tirados)
print("suben:", aviso["suben"])
print("bajan:", aviso["bajan"])

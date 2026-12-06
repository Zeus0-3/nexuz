r"""Demo del episodio 10: mapa de conceptos (conceptos.grafo) y lista MMR (aprender.mmr). Sin red.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep10\demo.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

import numpy as np

from pasos import paso2_limpiar as p2, paso3_agrupar as p3, paso4_explicar as p4
from v3 import aprender, conceptos, sesion

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'
registros = p2.quitar_repetidos(sesion.buscar({"pregunta": CONSULTA, "intencion": "como_lo_hicieron"}))   # caché
vec, X = p2.vectorizar([p2.texto(r) for r in registros])
terminos = p3.terminos_consulta(vec, CONSULTA)
Xg = p3.sin_consulta(X, vec, terminos)
km, _ = p3.elegir_k(Xg)
similitud, _, _ = p4.explicar(X, Xg, vec, terminos, km)
dejados = [int(i) for i in np.argsort(-similitud)[:10]]   # como si hubieras dejado los 10 más parecidos

print("== 1. El mapa de conceptos (8 nodos) ==")
red = conceptos.grafo(X, vec, dejados, km.labels_[dejados], "geotermia EAHE", n_max=8)
for n in red["nodos"]:
    print("  nodo %d: %-22s tamaño %2d grupo %2d" % (n["id"], n["label"], n["tamano"], n["grupo"]))
print("  nexos con la consulta:", sum(1 for e in red["nexos"] if e["desde"] == 0))
entre = [e for e in red["nexos"] if e["desde"] != 0]
print("  nexos entre conceptos:", len(entre))
for e in entre[:5]:
    print("   ", red["nodos"][e["desde"]]["label"], "<->", red["nodos"][e["hasta"]]["label"], "| documentos juntos:", e["juntos"])

print("\n== 2. Un ejemplo chiquito de MMR (3 documentos) ==")
sim = [1.0, 0.9, 0.6]
chico = np.array([[1, 0], [1, 0.1], [0, 1]])
print("  similitud a la consulta:", sim, "(el 0 y el 1 son casi iguales)")
print("  lambda=1.0 (solo relevancia):", aprender.mmr(sim, chico, 2, lambda_=1.0))
print("  lambda=0.7 (la de NexuZ)    :", aprender.mmr(sim, chico, 2, lambda_=0.7))

print("\n== 3. Lista de lectura real: top 10 por similitud contra MMR ==")
U = X.toarray()
U = U / np.where(np.linalg.norm(U, axis=1, keepdims=True) == 0, 1, np.linalg.norm(U, axis=1, keepdims=True))


def repetido(lista):
    """Promedio de coseno entre cada par de la lista (más alto = más parecidos entre sí)."""
    pares = [float(U[a] @ U[b]) for k, a in enumerate(lista) for b in lista[k + 1:]]
    return sum(pares) / len(pares)


top = [int(i) for i in np.argsort(-similitud)[:10]]
lista = aprender.mmr(similitud.tolist(), X, 10)
for nombre, ids in (("Top 10 por similitud", top), ("Lista MMR (lambda 0.7)", lista)):
    print(" ", nombre, "-> parecido promedio entre sí:", round(repetido(ids), 3))
    for i in ids[:5]:
        print("    %3d  %.3f  %s" % (i, similitud[i], registros[i]["titulo"][:70]))
print("  En ambas listas:", len(set(top) & set(lista)), "de 10")

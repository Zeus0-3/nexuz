r"""Demo del episodio 07: por qué apareció cada artículo (similitud coseno por palabra). Sin red.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep07\demo.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

from pasos import paso2_limpiar as p2, paso3_agrupar as p3, paso4_explicar as p4
from v3 import sesion

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'
registros = sesion.buscar({"pregunta": CONSULTA, "intencion": "como_lo_hicieron"})   # lee la caché
registros = p2.quitar_repetidos(registros)
vec, X = p2.vectorizar([p2.texto(r) for r in registros])
terminos = p3.terminos_consulta(vec, CONSULTA)
Xg = p3.sin_consulta(X, vec, terminos)
km, _ = p3.elegir_k(Xg)

similitud, por_que, puesto = p4.explicar(X, Xg, vec, terminos, km)

print("== 1. Las palabras de la consulta que están en el vocabulario ==")
print(terminos)

print("\n== 2. Cuántos artículos comparten alguna palabra con la consulta ==")
print(sum(1 for d in por_que if d), "de", len(registros))

orden = similitud.argsort()[::-1]
print("\n== 3. Los 3 artículos más parecidos y por qué ==")
for i in orden[:3]:
    print("\n", registros[i]["titulo"][:80])
    print("  similitud:", round(float(similitud[i]), 3))
    for palabra, aporte in sorted(por_que[i].items(), key=lambda p: -p[1]):
        print("   %-20s %.3f" % (palabra, aporte))
    print("  suma de aportes:", round(sum(por_que[i].values()), 3))

print("\n== 4. Un artículo sin ninguna palabra de la consulta ==")
vacios = [i for i, d in enumerate(por_que) if not d]
if vacios:
    i = vacios[0]
    print(registros[i]["titulo"][:80], "| similitud:", round(float(similitud[i]), 3), "| por_que:", por_que[i])
else:
    print("(todos comparten al menos una palabra)")

print("\n== 5. Puesto dentro del grupo (1 = el más típico) ==")
for g in range(km.n_clusters):
    miembros = [i for i in range(len(registros)) if km.labels_[i] == g]
    primero = [i for i in miembros if puesto[i] == 1][0]
    print("grupo %d: %d artículos | el más típico: %s" % (g, len(miembros), registros[primero]["titulo"][:60]))

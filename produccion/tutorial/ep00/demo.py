r"""Episodio 00. Un recorrido corto por lo que hace NexuZ, usando solo la caché de la consulta de geotermia.
Se corre desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep00\demo.py"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))   # para poder importar pasos/ y v3/

from pasos import paso1_buscar as p1, paso2_limpiar as p2, paso3_agrupar as p3
from v3 import llm

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'

print("NexuZ: pregunta -> búsqueda -> grupos -> enfoque\n")
print("1. Pregunta:", CONSULTA)
registros = p2.quitar_repetidos(p1.buscar(CONSULTA, 100))   # solo lee la caché (no gasta saldo)
print(f"2. OpenAlex (desde la caché): {len(registros)} artículos con resumen")
for r in registros[:3]:
    print(f"   - {r['titulo'][:70]} ({r['anio']})")

vec, X = p2.vectorizar([p2.texto(r) for r in registros])
print(f"3. TF-IDF: tabla de {X.shape[0]} documentos x {X.shape[1]} palabras")

terminos = p3.terminos_consulta(vec, CONSULTA)
Xg = p3.sin_consulta(X, vec, terminos) if terminos else X
km, _ = p3.elegir_k(Xg)
etiquetas = p3.nombrar_grupos(km, Xg, vec, terminos)
grupos = [{"etiqueta": ", ".join(list(dict.fromkeys(" ".join(e).split()))[:3]),
           "titulos": [r["titulo"] for r, g in zip(registros, km.labels_) if g == k][:3]}
          for k, e in enumerate(etiquetas)]
print(f"4. K-means: {len(grupos)} grupos")
for k, g in enumerate(grupos):
    print(f"   grupo {k}: {g['etiqueta']}")

pregunta = llm.respaldo(grupos, CONSULTA)   # versión sin LLM: no necesita Ollama
print("5. Pregunta de enfoque (respaldo sin LLM):")
print("  ", pregunta["pregunta"])
for o in pregunta["opciones"]:
    print("   *", o["texto"])
print("\nSiguen: tarjetas en 3 rondas, grafo de conceptos, lista de lectura y exportar. Eso lo construimos en el curso.")

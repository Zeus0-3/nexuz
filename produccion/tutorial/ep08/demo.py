r"""Demo del episodio 08: el LLM local con respaldo (v3/llm.py), con la caché de geotermia.
No gasta saldo de OpenAlex. Si Ollama tarda más que el límite, usa el respaldo (eso es lo que se muestra).
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep08\demo.py
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

from pasos import paso2_limpiar as p2, paso3_agrupar as p3
from v3 import llm, sesion

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'
registros = sesion.buscar({"pregunta": CONSULTA, "intencion": "como_lo_hicieron"})   # lee la caché
unicos = p2.quitar_repetidos(registros)
vec, X = p2.vectorizar([p2.texto(r) for r in unicos])
terminos = p3.terminos_consulta(vec, CONSULTA)
Xg = p3.sin_consulta(X, vec, terminos)
km, _ = p3.elegir_k(Xg)
etiquetas = p3.nombrar_grupos(km, Xg, vec, terminos)
grupos = [{"etiqueta": ", ".join(list(dict.fromkeys(" ".join(e).split()))[:3]),
           "titulos": [r["titulo"] for r, g in zip(unicos, km.labels_) if g == k][:3]}
          for k, e in enumerate(etiquetas)]

print("== 1. Los grupos que le damos al LLM ==")
for i, g in enumerate(grupos):
    print("%d. %s (%d títulos de ejemplo)" % (i + 1, g["etiqueta"], len(g["titulos"])))

print("\n== 2. El esquema JSON: la forma que debe tener la respuesta ==")
print(json.dumps(llm.ESQUEMA["required"]), "-> en cada opción:", json.dumps(llm.ESQUEMA["properties"]["opciones"]["items"]["required"]))

print("\n== 3. El respaldo sin LLM ==")
r = llm.respaldo(grupos, CONSULTA)
print(r["pregunta"])
for o in r["opciones"]:
    print(" -", o["consulta_acotada"][:90])
print("generado_por_llm:", r["generado_por_llm"])

print("\n== 4. La validación ==")
print("respuesta completa :", llm.valido(r, grupos))
print("falta una opción   :", llm.valido({"opciones": r["opciones"][:-1]}, grupos))
vacia = {"opciones": [dict(o) for o in r["opciones"]]}
vacia["opciones"][0]["consulta_acotada"] = "   "
print("consulta vacía     :", llm.valido(vacia, grupos))
print("sin opciones       :", llm.valido({}, grupos))

print("\n== 5. Modelo que no está instalado -> respaldo ==")
t = time.time()
r = llm.preguntar_enfoque(grupos, CONSULTA, "método", modelo="modelo-que-no-existe")
print("generado_por_llm:", r["generado_por_llm"], "| tardó %.1f s" % (time.time() - t))

print("\n== 6. Límite de tiempo: Ollama real con solo 3 segundos ==")
llm.LIMITE = 3
t = time.time()
r = llm.preguntar_enfoque(grupos, CONSULTA, "método", modelo="cuidadoso")
print("generado_por_llm:", r["generado_por_llm"], "| tardó %.1f s" % (time.time() - t))
print("opciones:", len(r["opciones"]), "| grupos:", len(grupos))
sys.stdout.flush()
os._exit(0)   # el hilo de Ollama puede seguir pensando; no esperamos

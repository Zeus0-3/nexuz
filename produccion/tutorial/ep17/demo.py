r"""Demo del episodio 17: P@10, nDCG@10, pozo ciego y clasificador, con ejemplos pequeños hechos a mano.
Los datos de juguete son inventados A PROPÓSITO para explicar (no son resultados). Sin red.
No toca datos/etiquetas ni datos/modelo.joblib: todo lo que escribe va a una carpeta temporal.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep17\demo.py
"""
import json
import sys
import tempfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

from evaluacion import metricas
from pasos import paso6_metricas as p6, paso7_clasificador as p7

TMP = Path(tempfile.mkdtemp())
p6.ETIQUETAS = TMP / "etiquetas"     # que el pozo de juguete no caiga en datos/etiquetas
p7.MODELO = TMP / "modelo.joblib"    # ni el modelo de juguete pise el real

print("== 1. Tres formas de ordenar 12 artículos de juguete (JUGUETE INVENTADO, no son resultados de NexuZ) ==")
por_que = [["heat"], ["heat", "air"], [], ["air"], ["heat", "air", "soil"], [], ["soil"], [], ["air"], [], ["heat"], []]
similitud = [0.1, 0.5, 0.0, 0.3, 0.9, 0.0, 0.2, 0.05, 0.7, 0.0, 0.4, 0.1]
o = p6.ordenes(por_que, similitud)
for nombre, orden in o.items():
    print(f"{nombre:15}", orden)

print("\n== 2. P@10 y nDCG@10 a mano (JUGUETE INVENTADO, no son resultados de NexuZ) ==")
relevantes = {0: 1, 1: 1, 4: 1, 8: 1, 2: 0, 3: 0}   # juez de juguete: 4 relevantes, 2 no, el resto sin etiqueta
print("etiquetas del juez (posición: 1 o 0):", relevantes)
for nombre, orden in o.items():
    print(f"{nombre:15} P@10 = {p6.p_en_10(orden, relevantes):.1f}   nDCG@10 = {p6.ndcg_en_10(orden, relevantes):.3f}")
mal = [2, 3, 5, 6, 7, 9, 10, 11, 0, 1, 4, 8]
bien = [0, 1, 4, 8, 2, 3, 5, 6, 7, 9, 10, 11]
print("mismos 4 relevantes, al final (lugares 9-12):", f"P@10 = {p6.p_en_10(mal, relevantes):.1f}", f"nDCG@10 = {p6.ndcg_en_10(mal, relevantes):.3f}")
print("mismos 4 relevantes, al principio          :", f"P@10 = {p6.p_en_10(bien, relevantes):.1f}", f"nDCG@10 = {p6.ndcg_en_10(bien, relevantes):.3f}")

print("\n== 2b. Mismo P@10, distinto nDCG@10 (tres relevantes en total) ==")
tres = {0: 1, 1: 1, 2: 1, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0, 9: 0}
A = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]   # los relevantes en los lugares 1, 2 y 3
B = [3, 0, 4, 2, 5, 6, 1, 7, 8, 9]   # los mismos relevantes en los lugares 2, 4 y 7
for nombre, orden in [("A (lugares 1,2,3)", A), ("B (lugares 2,4,7)", B)]:
    print(f"{nombre:18} P@10 = {p6.p_en_10(orden, tres):.1f}   nDCG@10 = {p6.ndcg_en_10(orden, tres):.3f}")

print("\n== 3. Pozo ciego de juguete ==")
registros = [{"openalex_id": f"W{i}", "titulo": f"Artículo {i}", "enlace": f"https://openalex.org/W{i}"} for i in range(12)]
r = {"base": "openalex", "terminos": ["heat", "air"], "registros": registros, "orden": o}
ruta = p6.guardar_pozo(r, "juguete", k=3)
tabla = pd.read_csv(ruta, dtype=str, keep_default_na=False, encoding="utf-8-sig")
print("top 3 de cada sistema, sin repetidos y revueltos con semilla 42:")
print(tabla[["openalex_id", "relevante"]].T.to_string(header=False))
print("columna 'relevante' vacía:", (tabla["relevante"] == "").all())
p6.guardar_etiqueta("juguete.csv", "W4", 1)
print("después de calificar W4 con 1:", {a: v for a, v in p6.guardar_etiqueta("juguete.csv").items() if v})

print("\n== 4. metricas.medir con respuestas de juguete (JUGUETE INVENTADO, no son resultados de NexuZ) ==")
pozo = {"clave": "juguete", "ordenes": {k: [f"W{i}" for i in orden] for k, orden in o.items()}}
resp = pd.DataFrame({"openalex_id": [f"W{i}" for i in relevantes], "relevante": [str(v) for v in relevantes.values()]})
print(pd.DataFrame(metricas.medir(pozo, resp)).to_string(index=False))

print("\n== 5. El pozo real de geotermia (solo cómo está armado, sin etiquetas) ==")
real = json.loads((Path(__file__).resolve().parents[3] / "evaluacion" / "pozos" / "geotermia.json").read_text(encoding="utf-8"))
print("consulta:", real["consulta"])
print("recibidos:", real["recibidos"], "| sistemas:", list(real["ordenes"]))
union = {a for orden in real["ordenes"].values() for a in orden[:10]}
print("artículos distintos en el pozo ciego (top 10 de los tres juntos):", len(union), "de un máximo de 30")

print("\n== 6. Clasificador contra el tonto (12 textos de juguete) ==")
textos = ["earth air heat exchanger soil temperature", "earth tube heat exchanger cooling building", "ground air heat exchanger design soil",
          "earth air tunnel thermal performance soil", "buried pipe air cooling soil heat transfer", "earth air heat exchanger greenhouse soil",
          "deep learning image classification network", "neural network language model training", "stock market price prediction model",
          "social media sentiment analysis tweets", "protein folding molecular biology", "football match results season"]
y = [1] * 6 + [0] * 6
resumen, si, no = p7.entrenar(textos, y)
print(resumen)
print("empujan a relevante:", ", ".join(si))
print("empujan a no relevante:", ", ".join(no))
print("probabilidad de 'earth air heat soil':", p7.probabilidades(["earth air heat soil"]).round(2))

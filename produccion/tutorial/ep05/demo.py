r"""Demo del episodio 05: limpiar texto y TF-IDF con la caché de geotermia. Sin red.
Correr desde la raíz del repo: .venv\Scripts\python.exe produccion\tutorial\ep05\demo.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

from pasos import paso2_limpiar as p2
from v3 import sesion

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'
registros = sesion.buscar({"pregunta": CONSULTA, "intencion": "como_lo_hicieron"})   # lee la caché

print("== 1. Quitar repetidos ==")
unicos = p2.quitar_repetidos(registros)
print("artículos en la caché:", len(registros), "| sin repetidos:", len(unicos))

print("\n== 2. Limpiar un texto ==")
r = unicos[0]
print("título:", r["titulo"])
print("texto limpio (primeros 200 caracteres):")
print(p2.texto(r)[:200])

print("\n== 3. Stopwords ==")
palabras = p2.lista_stopwords()
print("cuántas palabras se ignoran:", len(palabras))
print("algunas:", palabras[:12])

print("\n== 4. Vectorizar todo ==")
textos = [p2.texto(r) for r in unicos]
vec, X = p2.vectorizar(textos)
print("forma de la matriz (artículos, términos):", X.shape)
print("celdas distintas de cero:", X.nnz, "de", X.shape[0] * X.shape[1])
print("norma del primer renglón:", round(float((X[0].multiply(X[0])).sum() ** 0.5), 4))

print("\n== 5. Una matriz pequeña: 3 documentos y sus 6 términos con más peso ==")
terminos = vec.get_feature_names_out()
densa = X[:3].toarray()
pesos = densa.sum(axis=0)
top = pesos.argsort()[::-1][:6]
print("%-34s" % "término", "doc1   doc2   doc3")
for j in top:
    print("%-34s" % terminos[j], "  ".join("%.3f" % densa[i, j] for i in range(3)))
for i in range(3):
    print("doc%d: %s" % (i + 1, unicos[i]["titulo"][:70]))

print("\n== 6. Los términos con más peso del primer artículo ==")
fila = densa[0]
for j in fila.argsort()[::-1][:5]:
    print("%-28s %.3f" % (terminos[j], fila[j]))

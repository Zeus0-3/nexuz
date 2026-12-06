"""NexuZ: convierte una consulta vaga en grupos de artículos de OpenAlex (TF-IDF + K-means).

Uso:  python nexuz.py agrivoltaic
La página se abre sola en el navegador. Desde ahí se busca, se refina con un clic en un
término de un grupo, se etiqueta Sí/No y se calcula la evaluación. Ctrl+C la cierra.
"""
import re
import sys

from pasos.paso1_buscar import buscar
from pasos.paso2_limpiar import quitar_repetidos, texto, vectorizar
from pasos.paso3_agrupar import elegir_k, mapa_2d, nombrar_grupos, sin_consulta, terminos_consulta
from pasos.paso4_explicar import explicar
from pasos.paso5_pagina import escribir_pagina, guardar_figuras
from pasos.paso6_metricas import guardar_pozo, ordenes
from pasos.paso7_clasificador import probabilidades
from pasos.paso8_servidor import iniciar


def analizar(base, terminos=()):
    """Corre los pasos 1 a 4 y junta todo lo que usan la página y la evaluación."""
    consulta = " AND ".join([base] + [f'"{t}"' for t in terminos])
    recibidos = buscar(consulta)                                      # paso 1
    registros = quitar_repetidos(recibidos)                           # paso 2
    if len(registros) < 20:
        sys.exit(f"Solo llegaron {len(registros)} artículos. Prueba una consulta más amplia.")
    textos = [texto(reg) for reg in registros]
    vec, X = vectorizar(textos)
    palabras = terminos_consulta(vec, consulta)                       # paso 3
    if not palabras:
        sys.exit("Ninguna palabra de la consulta quedó en el vocabulario. Prueba otra consulta.")
    Xg = sin_consulta(X, vec, palabras)
    km, tabla = elegir_k(Xg)
    xy = mapa_2d(Xg)
    similitud, por_que, puesto_grupo = explicar(X, Xg, vec, palabras, km)   # paso 4
    orden = ordenes(por_que, similitud)
    prob = probabilidades(textos)

    puesto_nexuz = {i: p + 1 for p, i in enumerate(orden["nexuz"])}
    for i, reg in enumerate(registros):
        reg.update(grupo=int(km.labels_[i]), x=float(xy[i, 0]), y=float(xy[i, 1]),
                   similitud=round(float(similitud[i]), 3), por_que=por_que[i],
                   puesto_nexuz=puesto_nexuz[i], puesto_grupo=int(puesto_grupo[i]),
                   prob=None if prob is None else round(float(prob[i]), 2))
    grupos = [{"etiquetas": e, "tamano": int((km.labels_ == g).sum())}
              for g, e in enumerate(nombrar_grupos(km, Xg, vec, palabras))]
    return {"consulta": consulta, "base": base, "terminos": list(terminos), "palabras": palabras,
            "recibidos": len(recibidos), "repetidos": len(recibidos) - len(registros),
            "vocabulario": len(vec.vocabulary_), "k": km.n_clusters, "tabla": tabla,
            "grupos": grupos, "registros": registros, "orden": orden}


def generar(base, terminos=()):
    """Analiza, guarda el CSV para etiquetar, las figuras y la página. Devuelve el nombre de la página."""
    r = analizar(base, terminos)
    nombre = re.sub(r"\W+", "_", r["consulta"]).strip("_")
    r["pozo"] = guardar_pozo(r, nombre).name                          # paso 6
    guardar_figuras(r, nombre)                                        # paso 5
    escribir_pagina(r, nombre)
    print(f"{r['consulta']}: {len(r['registros'])} artículos en {r['k']} grupos")
    return f"{nombre}.html"


if __name__ == "__main__":
    from evaluar import evaluar   # aquí y no arriba, porque evaluar.py también importa este archivo
    if len(sys.argv) < 2:
        sys.exit("Uso: python nexuz.py <consulta> [término para refinar ...]")
    iniciar(generar(sys.argv[1], sys.argv[2:]), generar, evaluar)     # paso 8

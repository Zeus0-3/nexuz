"""v3, partes 2 a 5: enfoque, tarjetas, rondas Rocchio y resultado.
Todo se hace sobre los mismos ~100 documentos de la búsqueda: no gasta saldo de OpenAlex."""
import random
import re

import numpy as np

from pasos import paso2_limpiar as p2, paso3_agrupar as p3
from pasos.paso6_metricas import guardar_etiqueta, ordenes
from v3 import aprender, conceptos, exportar, llm, sesion

# Términos de cada intención: entran a la consulta con peso menor (como Rocchio).
PISTAS = {"entender": "introduction overview tutorial review", "formula": "equation model derivation method",
          "ejemplos": "case study application example", "como_lo_hicieron": "experimental setup measured simulation",
          "validar": "validation comparison accuracy error"}
MAX_RONDAS = 3


def matriz(s):
    vec, X = p2.vectorizar([p2.texto(r) for r in s["registros"]])
    return vec, X


def tarjeta(r, i):
    """Lo que ve el usuario en cada tarjeta (sin el 'por qué', la ronda 1 es a ciegas)."""
    return {"i": i, "titulo": r["titulo"], "resumen": (r.get("resumen") or "")[:700], "anio": r.get("anio"),
            "tipo": r.get("tipo"), "fuente": r.get("fuente"), "enlace": r.get("enlace"),
            "acceso_abierto": r.get("acceso_abierto")}


def vista(s, v):
    """Guarda la última pantalla en la sesión (para retomar) y la devuelve."""
    s["paso"], s["vista"] = v["paso"], v
    sesion.guardar(s)
    return v


def enfoque(d):
    s = sesion.abrir(d["id"])
    if s.get("vista") and s["paso"] != "buscado":   # ya estaba calculado
        return s["vista"]
    s["registros"] = p2.quitar_repetidos(s["registros"])
    if len(s["registros"]) < 12:
        raise ValueError(f"Llegaron solo {len(s['registros'])} documentos. Prueba en inglés o con menos filtros.")
    vec, X = matriz(s)
    terminos = p3.terminos_consulta(vec, s["pregunta"])
    Xg = p3.sin_consulta(X, vec, terminos) if terminos else X
    km, _ = p3.elegir_k(Xg)
    etiquetas = p3.nombrar_grupos(km, Xg, vec, terminos)
    grupos = [{"etiqueta": ", ".join(list(dict.fromkeys(" ".join(e).split()))[:3]),   # sin palabras repetidas
               "titulos": [r["titulo"] for r, g in zip(s["registros"], km.labels_) if g == k][:3]}
              for k, e in enumerate(etiquetas)]
    pregunta = (llm.respaldo(grupos, s["pregunta"]) if d.get("sin_llm")
                else llm.preguntar_enfoque(grupos, s["pregunta"], s["modo"]))
    otra = sesion.abrir(s["id"])
    if otra["paso"] != "buscado":   # "seguir sin LLM" ganó mientras el LLM pensaba
        return otra["vista"]
    s["grupo_doc"] = km.labels_.tolist()
    puntos = [[round(x, 3), round(y, 3), g] for (x, y), g in zip(p3.mapa_2d(Xg).tolist(), s["grupo_doc"])]
    return vista(s, {"paso": "enfoque", "pregunta": pregunta, "grupos": grupos, "puntos": puntos})


def consulta(s, vec, X):
    """Vector de la consulta: texto acotado + centro del grupo elegido + pistas de la intención."""
    q = vec.transform([s["acotada"]]).toarray()[0]
    miembros = [i for i, g in enumerate(s["grupo_doc"]) if g == s["opcion"]]
    q = q + 0.5 * aprender._media(X, miembros) + 0.3 * vec.transform([PISTAS.get(s.get("intencion"), "")]).toarray()[0]
    dejados = [i for r in s["rondas"] for i in r["dejados"]]
    tirados = [i for r in s["rondas"] for i in r["tirados"]]
    return aprender.rocchio(q, X, dejados, tirados), dejados


def elegir(d):
    """Ronda 1 = pozo a ciegas: top 10 de palabras clave, OpenAlex y NexuZ, revuelto."""
    s = sesion.abrir(d["id"])
    if d.get("general"):   # evaluación: la pregunta tal cual, sin acotar a un grupo
        s["opcion"], texto = -1, s["pregunta"]
    else:
        s["opcion"] = int(d["opcion"])
        texto = s["vista"]["pregunta"]["opciones"][s["opcion"]]["consulta_acotada"]
    s["acotada"] = re.sub(r'"|\b(AND|OR|NOT)\b', " ", texto)   # el LLM a veces escribe sintaxis booleana
    s["rondas"], vec, X = [], *matriz(s)
    q, _ = consulta(s, vec, X)
    similitud = (X @ q).tolist()
    columnas = [vec.vocabulary_[t] for t in p3.terminos_consulta(vec, s["pregunta"])]
    por_que = [[c for c in columnas if X[i, c] > 0] for i in range(X.shape[0])]
    s["pozo"] = str(aprender.pozo_tarjetas(s["registros"], similitud, por_que, [s["acotada"]], s["pregunta"],
                                           f"sesion_{s['id']}"))
    s["ordenes"] = ordenes(por_que, similitud)   # se guardan para medir P@10 y nDCG@10
    indices = sorted({i for o in s["ordenes"].values() for i in o[:10]})
    random.Random(42).shuffle(indices)
    s["vistos"] = indices
    return vista(s, {"paso": "tarjetas", "ronda": 1, "tarjetas": [tarjeta(s["registros"][i], i) for i in indices]})


def ronda(d):
    """Guarda lo dejado/tirado y, con Rocchio, reordena los mismos documentos (10 nuevos)."""
    s = sesion.abrir(d["id"])
    s["rondas"].append({"dejados": d["dejados"], "tirados": d["tirados"]})
    if len(s["rondas"]) == 1:   # etiquetas del pozo para P@10 y nDCG@10
        for i in d["dejados"] + d["tirados"]:
            guardar_etiqueta(s["pozo"], s["registros"][i]["openalex_id"], int(i in d["dejados"]))
    if len(s["rondas"]) >= MAX_RONDAS or d.get("terminar"):
        return resultado({"id": s["id"]}, s)
    vec, X = matriz(s)
    q, _ = consulta(s, vec, X)
    nuevos = [i for i in np.argsort(-(X @ q)) if i not in s["vistos"]][:10]
    s["vistos"] += [int(i) for i in nuevos]
    aviso = aprender.aviso_ronda(X, vec, d["dejados"], d["tirados"])
    return vista(s, {"paso": "tarjetas", "ronda": len(s["rondas"]) + 1, "aviso": aviso,
                     "tarjetas": [tarjeta(s["registros"][i], int(i)) for i in nuevos]})


def resultado(d, s=None):
    """Grafo de conceptos (con lo dejado) y lista de lectura MMR de tamaño n."""
    s = s or sesion.abrir(d["id"])
    vec, X = matriz(s)
    q, dejados = consulta(s, vec, X)
    similitud = X @ q
    dejados = dejados or [int(i) for i in np.argsort(-similitud)[:10]]   # si no dejó nada
    red = conceptos.grafo(X, vec, dejados, [s["grupo_doc"][i] for i in dejados], s["pregunta"],
                          int(d.get("conceptos", 40)))
    nombres = vec.get_feature_names_out()
    lista = []
    for i in aprender.mmr(similitud.tolist(), X, int(d.get("n", 10))):
        aporte = X[i].toarray()[0] * q   # términos que acercan el documento a tu consulta
        lista.append({**tarjeta(s["registros"][i], i),
                      "por_que": [str(nombres[j]) for j in np.argsort(-aporte)[:4] if aporte[j] > 0]})
    s["conceptos"] = [n["label"] for n in red["nodos"][1:]]
    s["lectura"] = lista
    return vista(s, {"paso": "resultado", "red": red, "lista": lista, "pago": s.get("pago", []),
                     "n": int(d.get("n", 10)), "conceptos": int(d.get("conceptos", 40))})


def exportar_sesion(d):
    s = sesion.abrir(d["id"])
    lectura = [{**s["registros"][r["i"]], "abierto": r["acceso_abierto"]} for r in s.get("lectura", [])]
    return {"archivos": exportar.guardar({**s, "registros": lectura})}

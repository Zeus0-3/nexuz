"""Calcula P@10 y nDCG@10 de los tres sistemas con las respuestas de los evaluadores.
Uso: python -m evaluacion.metricas [carpeta_de_respuestas]
Lee evaluacion/respuestas/respuestas_<clave>.csv y escribe tablas y figuras en resultados/evaluacion/."""
import json
import sys
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")   # sin ventana: solo guarda la imagen
import matplotlib.pyplot as plt   # noqa: E402

from pasos import RAIZ   # noqa: E402
from pasos.paso6_metricas import ndcg_en_10, p_en_10   # noqa: E402
from pasos.paso7_clasificador import entrenar   # noqa: E402

AQUI = Path(__file__).parent
SALIDA = RAIZ / "resultados" / "evaluacion"


def medir(pozo, respuestas):
    """Una fila por sistema. Los artículos se vuelven posiciones de la lista de 100 de ese tema."""
    lugar = {a: i for i, a in enumerate(pozo["ordenes"]["openalex"])}
    relevantes = {lugar[a]: int(v) for a, v in zip(respuestas["openalex_id"], respuestas["relevante"]) if a in lugar}
    filas = []
    for sistema, ids in pozo["ordenes"].items():
        orden = [lugar[a] for a in ids]
        filas.append({"tema": pozo["clave"], "sistema": sistema, "juzgados": len(relevantes),
                      "relevantes": sum(relevantes.values()), "p10": p_en_10(orden, relevantes),
                      "ndcg10": round(ndcg_en_10(orden, relevantes), 3)})
    return filas


def figura(tabla):
    """Barras de P@10 y nDCG@10 promedio por sistema."""
    promedio = tabla.groupby("sistema")[["p10", "ndcg10"]].mean().reindex(["palabras_clave", "openalex", "nexuz"])
    eje = promedio.plot.bar(rot=0, figsize=(7, 4), color=["#7c8aa5", "#a78bfa"])
    eje.set_ylim(0, 1)
    eje.set_ylabel("promedio en los temas")
    eje.set_title("P@10 y nDCG@10 por sistema")
    plt.tight_layout()
    plt.savefig(SALIDA / "metricas.png", dpi=200)


def main(carpeta):
    filas, textos, y, conteos = [], [], [], []
    for archivo in sorted(Path(carpeta).glob("respuestas_*.csv")):
        respuestas = pd.read_csv(archivo, dtype=str, encoding="utf-8-sig")
        respuestas = respuestas[respuestas["relevante"].isin(["0", "1"])]
        pozo = json.loads((AQUI / "pozos" / f"{respuestas['tema'].iloc[0]}.json").read_text(encoding="utf-8"))
        filas += medir(pozo, respuestas)
        texto = {t["openalex_id"]: f"{t['titulo']} {t['resumen']}" for t in pozo["tarjetas"]}
        textos += [texto[a] for a in respuestas["openalex_id"]]
        y += respuestas["relevante"].astype(int).tolist()
        conteos.append({"tema": pozo["clave"], "consulta": pozo["consulta"], "total_api": pozo["total_api"],
                        "total_web": "", "evaluador": respuestas["evaluador"].iloc[0]})
    if not filas:
        raise SystemExit(f"No hay respuestas en {carpeta}.")
    SALIDA.mkdir(parents=True, exist_ok=True)
    tabla = pd.DataFrame(filas)
    tabla.to_csv(SALIDA / "metricas_por_tema.csv", index=False)
    tabla.groupby("sistema")[["p10", "ndcg10"]].agg(["mean", "std"]).round(3).to_csv(SALIDA / "metricas_promedio.csv")
    pd.DataFrame(conteos).to_csv(SALIDA / "conteos.csv", index=False)   # total_web se llena a mano en openalex.org
    figura(tabla)
    print(tabla.to_string(index=False))
    if len(y) >= 10 and min(y.count(0), y.count(1)) >= 3:
        resumen, si, no = entrenar(textos, y)
        resumen.to_csv(SALIDA / "clasificador.csv")
        print(resumen, "\nempujan a relevante:", ", ".join(si), "\nempujan a no relevante:", ", ".join(no))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else AQUI / "respuestas")

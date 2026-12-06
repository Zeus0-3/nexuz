"""Paso 5. Escribir la página HTML y las figuras para el documento en resultados/."""
import json

import matplotlib
matplotlib.use("Agg")   # dibujar sin abrir ventanas
import matplotlib.pyplot as plt
import pandas as pd

from pasos import RAIZ

RESULTADOS = RAIZ / "resultados"
COLORES = ["#2E6FBF", "#2E8B57", "#C0602A", "#8E5BB5", "#B8860B", "#2A9D8F"]   # los mismos de la página


def escribir_pagina(r, nombre):
    """Mete los datos como JSON dentro de la plantilla y guarda resultados/<nombre>.html."""
    plantilla = (RAIZ / "pasos" / "plantilla.html").read_text(encoding="utf-8")
    datos = json.dumps(r, ensure_ascii=False).replace("</", "<\\/")   # que un título no cierre el <script>
    RESULTADOS.mkdir(exist_ok=True)
    ruta = RESULTADOS / f"{nombre}.html"
    ruta.write_text(plantilla.replace("__DATOS__", datos), encoding="utf-8")
    return ruta


def guardar_figuras(r, nombre):
    """Tabla de silhouette por k (CSV) y mapa 2D de los grupos (PNG)."""
    RESULTADOS.mkdir(exist_ok=True)
    pd.DataFrame(r["tabla"]).to_csv(RESULTADOS / f"{nombre}_silhouette.csv", index=False)

    fig, ax = plt.subplots(figsize=(6, 4.5))
    for g, grupo in enumerate(r["grupos"]):
        puntos = [d for d in r["registros"] if d["grupo"] == g]
        ax.scatter([d["x"] for d in puntos], [d["y"] for d in puntos], s=12, color=COLORES[g],
                   label=f"{g + 1}: " + ", ".join(grupo["etiquetas"][:3]))
    ax.set_title(f"{r['consulta']} · k = {r['k']}")
    ax.set_xlabel("componente 1")
    ax.set_ylabel("componente 2")
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(RESULTADOS / f"{nombre}_grupos_2d.png", dpi=150)
    plt.close(fig)

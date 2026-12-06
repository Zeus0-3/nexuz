"""Genera informe/secciones/05_resultados_generado.qmd con las tablas y la figura de la evaluación.
Uso (desde la raíz): python informe/generar_resultados.py
Lee resultados/evaluacion/*.csv. Si faltan, escribe un aviso de resultados pendientes. No inventa números."""
import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "resultados" / "evaluacion"
SALIDA = RAIZ / "informe" / "secciones" / "05_resultados_generado.qmd"
AVISO = "[RESULTADOS PENDIENTES: faltan las respuestas de los evaluadores]"
ARCHIVOS = [("metricas_por_tema.csv", "Tabla de métricas por tema y sistema"),
            ("metricas_promedio.csv", "Tabla de promedio y desviación estándar por sistema"),
            ("clasificador.csv", "Tabla del clasificador contra el clasificador «tonto»"),
            ("conteos.csv", "Tabla de conteos de resultados por consulta")]


def leer(nombre):
    """Filas del CSV como lista de listas; None si no existe."""
    ruta = ENTRADA / nombre
    if not ruta.exists():
        return None
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return [fila for fila in csv.reader(f) if fila]


def tabla_md(filas):
    """Convierte filas (la primera es el encabezado) en tabla Markdown."""
    ancho = max(len(f) for f in filas)
    filas = [f + [""] * (ancho - len(f)) for f in filas]
    lineas = ["| " + " | ".join(filas[0]) + " |", "|" + "---|" * ancho]
    lineas += ["| " + " | ".join(f) + " |" for f in filas[1:]]
    return "\n".join(lineas)


def main():
    partes = ["## Resultados de la evaluación {#sec-resultados-generados}\n"]
    hay = False
    for n, (nombre, titulo) in enumerate(ARCHIVOS, 1):
        filas = leer(nombre)
        if filas is None:
            continue
        hay = True
        if nombre == "metricas_promedio.csv" and len(filas) > 2:
            filas = filas[:1] + filas[2:]   # el CSV trae dos filas de encabezado (métrica y estadístico)
        partes.append(f"{tabla_md(filas)}\n\n: {titulo}. Fuente: `resultados/evaluacion/{nombre}`.\n")
    if (ENTRADA / "metricas.png").exists():
        hay = True
        partes.append("![P@10 y nDCG@10 promedio por sistema](../resultados/evaluacion/metricas.png){width=70%}\n")
    if not hay:
        partes = [f"## Resultados de la evaluación {{#sec-resultados-generados}}\n\n**{AVISO}**\n"]
    SALIDA.write_bytes("\n".join(partes).encode("utf-8"))
    print("escrito", SALIDA, "(con datos)" if hay else "(aviso de pendientes)")


if __name__ == "__main__":
    main()

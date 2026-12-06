"""Llena #tabla-resultados de capitulos/cap5.html con resultados/evaluacion/*.csv y vuelve a armar la presentación.
Si los CSV no existen deja [RESULTADOS PENDIENTES]. Uso: python generar_resultados.py"""
import csv, pathlib, re
AQUI = pathlib.Path(__file__).resolve().parent
EVAL = AQUI.parent / "resultados" / "evaluacion"
CAP5 = AQUI / "capitulos" / "cap5.html"
PAT = re.compile(r'(<div id="tabla-resultados"[^>]*>).*?(</div>)', re.S)
NOMBRES = {"palabras_clave": "Palabras clave", "openalex": "Orden OpenAlex", "nexuz": "NexuZ"}

def filas(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.reader(f) if any(c.strip() for c in r)]

def promedio():
    # to_csv de un groupby con columnas (métrica, estadístico): 2 filas de encabezado y datos con sistema + 4 columnas
    datos = [r for r in filas(EVAL / "metricas_promedio.csv")[2:] if len(r) >= 5 and r[1].strip()]
    return [(r[0], r[1], r[3]) for r in datos]       # sistema, P@10 media, nDCG@10 media

def tabla():
    if not (EVAL / "metricas_promedio.csv").exists() or not (EVAL / "metricas_por_tema.csv").exists():
        return "[RESULTADOS PENDIENTES]"
    prom = promedio()
    if not prom:
        return "[RESULTADOS PENDIENTES]"
    t = ['<table class="res"><tr><th>Sistema</th><th>P@10</th><th>nDCG@10</th></tr>']
    for s, p, n in prom:
        t.append(f"<tr><td>{NOMBRES.get(s, s)}</td><td>{p}</td><td>{n}</td></tr>")
    t.append("</table>")
    return "".join(t) + '<p class="tenue">Promedio de 5 temas, un experto por tema (resultados/evaluacion/).</p>'

def main():
    html = CAP5.read_text(encoding="utf-8").replace("\r\n", "\n")
    nuevo = PAT.sub(lambda m: m.group(1) + tabla() + m.group(2), html, count=1)
    CAP5.write_bytes(nuevo.encode("utf-8"))
    import armar; armar.main()
    print("tabla:", "pendiente" if "PENDIENTES" in tabla() else "llena")

if __name__ == "__main__":
    main()

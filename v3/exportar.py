"""Exporta una sesion: nota Markdown (Obsidian) y BibTeX. Guarda en resultados/.
La imagen del grafo NO sale de aqui: se baja desde el navegador con
red.canvas.frame.canvas.toDataURL("image/png") (vis-network)."""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RESULTADOS = RAIZ / "resultados"


def marca(r):
    # verde = abierto, morado = de pago; None = no se sabe (cache vieja)
    abierto = r.get("abierto")
    return "🟢 abierto" if abierto else ("🟣 de pago" if abierto is False else "⚪ sin dato")


def a_markdown(s):
    lineas = [f"# {s.get('pregunta', '')}", "",
              f"- Sesion: {s.get('id')} · modo: {s.get('modo')} · intencion: {s.get('intencion')}", ""]
    conceptos = s.get("conceptos") or []
    if conceptos:
        lineas += ["## Conceptos", ""] + [f"- [[{c}]]" for c in conceptos] + [""]
    lineas += ["## Documentos", ""]
    for r in s.get("registros", []):
        titulo = r.get("titulo") or "(sin titulo)"
        enlace = r.get("enlace") or r.get("doi")
        texto = f"[{titulo}]({enlace})" if enlace else titulo
        lineas.append(f"- {texto} ({r.get('anio')}) · {r.get('tipo') or 'tipo ?'} · {marca(r)}")
    return "\n".join(lineas) + "\n"


def clave_bib(r, i):
    autor = (r.get("autores") or ["anonimo"])[0] if isinstance(r.get("autores"), list) else str(r.get("autores") or "anonimo")
    apellido = re.sub(r"\W", "", autor.split()[-1] if autor.split() else "anonimo")
    return f"{apellido}{r.get('anio') or ''}_{i}"


def a_bibtex(registros):
    entradas = []
    for i, r in enumerate(registros, 1):
        tipo = "book" if r.get("tipo") in ("book", "book-chapter") else "article"
        autores = r.get("autores") or []
        autores = " and ".join(autores) if isinstance(autores, list) else str(autores)
        campos = {"title": r.get("titulo"), "author": autores, "year": r.get("anio"),
                  "journal" if tipo == "article" else "publisher": r.get("fuente"),
                  "doi": (r.get("doi") or "").replace("https://doi.org/", ""), "url": r.get("enlace")}
        cuerpo = ",\n".join(f"  {k} = {{{v}}}" for k, v in campos.items() if v)
        entradas.append(f"@{tipo}{{{clave_bib(r, i)},\n{cuerpo}\n}}")
    return "\n\n".join(entradas) + "\n"


def guardar(s):
    RESULTADOS.mkdir(exist_ok=True)
    base = RESULTADOS / f"sesion_{s.get('id')}"
    base.with_suffix(".md").write_text(a_markdown(s), encoding="utf-8")
    base.with_suffix(".bib").write_text(a_bibtex(s.get("registros", [])), encoding="utf-8")
    return [str(base.with_suffix(".md")), str(base.with_suffix(".bib"))]


if __name__ == "__main__":
    # uso: python v3/exportar.py datos/sesiones/<id>.json
    print(guardar(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))

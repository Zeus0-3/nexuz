"""Arma el sitio de GitHub Pages en _sitio/ (no se sube nada: eso lo decide Zeus).
Uso: .venv/Scripts/python publicar/armar_sitio.py   y luego   python -m http.server -d _sitio 8080
Publicar: dentro de _sitio/ (rama gh-pages):  git add -A ; git commit -m "..." ; git push origin gh-pages
Antes: quarto render en libros/curso y libros/manual, y presentacion/armar.py + pdf.py + informe."""
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SITIO = RAIZ / "_sitio"
PIEZAS = {   # origen -> destino dentro del sitio
    "web": "app",
    "libros/curso/_book": "curso",
    "libros/manual/_book": "manual",
    "presentacion/assets": "presentacion/assets",
    "produccion/animaciones": "produccion/animaciones",   # la presentación las abre con ../produccion/
    "web/fuentes": "web/fuentes",                         # las animaciones usan ../../web/fuentes
}
ARCHIVOS = {
    "presentacion/NexuZ_presentacion.html": "presentacion/index.html",
    "presentacion/NexuZ_presentacion.pdf": "pdf/NexuZ_presentacion.pdf",
    "informe/_salida/informe.pdf": "pdf/NexuZ_informe.pdf",
    "publicar/portada.html": "index.html",
}
FUERA = shutil.ignore_patterns("__pycache__", "capturas", "*.md", "*.py")


def armar():
    SITIO.mkdir(exist_ok=True)
    for viejo in SITIO.iterdir():   # vacía el sitio pero conserva .git (la rama gh-pages ya publicada)
        if viejo.name != ".git":
            shutil.rmtree(viejo) if viejo.is_dir() else viejo.unlink()
    for origen, destino in PIEZAS.items():
        shutil.copytree(RAIZ / origen, SITIO / destino, ignore=FUERA)
    for origen, destino in ARCHIVOS.items():
        if not (RAIZ / origen).exists():
            print("falta (se omite):", origen)
            continue
        (SITIO / destino).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ / origen, SITIO / destino)
    (SITIO / ".nojekyll").write_bytes(b"")   # que GitHub sirva carpetas que empiezan con _
    total = sum(f.stat().st_size for f in SITIO.rglob("*") if f.is_file() and ".git" not in f.parts)
    print(f"sitio listo en {SITIO} ({total / 1e6:.1f} MB)")


if __name__ == "__main__":
    armar()

"""Después de renderizar: copia el CSS compartido y las fuentes dentro de _book/ y ajusta el enlace,
para que el HTML funcione al copiar solo la carpeta _book/."""
import pathlib, re, shutil
aqui = pathlib.Path(__file__).resolve().parent
libro = aqui / "_book"
shutil.copy(aqui.parent / "estilo-libros.css", libro / "estilo-libros.css")
shutil.copytree(aqui.parent / "fuentes", libro / "fuentes", dirs_exist_ok=True)
for h in libro.glob("*.html"):
    t = h.read_text(encoding="utf-8")
    h.write_bytes(t.replace('href="../estilo-libros.css"', 'href="estilo-libros.css"').encode("utf-8"))

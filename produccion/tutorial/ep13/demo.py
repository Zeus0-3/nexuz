"""Episodio 13. Lee web/index.html con html.parser y cuenta sus piezas (no usa red ni caché)."""
from html.parser import HTMLParser
from pathlib import Path

ARCHIVO = Path("web/index.html")


class Lector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.etiquetas = {}
        self.pantallas = []   # (id, clases) de cada <section>
        self.ids = []
        self.controles = {}   # input, select, button, textarea

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.etiquetas[tag] = self.etiquetas.get(tag, 0) + 1
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "section":
            self.pantallas.append((a.get("id"), a.get("class")))
        if tag in ("input", "select", "button", "textarea"):
            self.controles[tag] = self.controles.get(tag, 0) + 1


texto = ARCHIVO.read_text(encoding="utf-8")
lector = Lector()
lector.feed(texto)

print(f"Archivo: {ARCHIVO} ({len(texto.splitlines())} líneas)")
print(f"\nPantallas (<section>): {len(lector.pantallas)}")
for ident, clases in lector.pantallas:
    print(f"  id={ident:<10} class={clases}")
print(f"\nElementos con id: {len(lector.ids)}")
print("  " + ", ".join(lector.ids))
print("\nControles de formulario:")
for tag, n in sorted(lector.controles.items()):
    print(f"  <{tag}>: {n}")
print("\nLas 8 etiquetas más usadas:")
for tag, n in sorted(lector.etiquetas.items(), key=lambda p: (-p[1], p[0]))[:8]:
    print(f"  <{tag}>: {n}")

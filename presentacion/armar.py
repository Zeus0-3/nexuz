"""Arma la presentación: mete capitulos/cap0..cap6.html en index.html y deja una copia autocontenida."""
import base64, pathlib, re
AQUI = pathlib.Path(__file__).resolve().parent
INDEX = AQUI / "index.html"
SALIDA = AQUI / "NexuZ_presentacion.html"        # copia autocontenida (fuentes incrustadas)
CAPS = [AQUI / "capitulos" / f"cap{i}.html" for i in range(7)]
PAT = re.compile(r"(<!-- @@CAPITULOS@@ -->).*?(<!-- @@/CAPITULOS@@ -->)", re.S)

def leer(p): return p.read_text(encoding="utf-8").replace("\r\n", "\n")
def escribir(p, t): p.write_bytes(t.encode("utf-8"))

def main():
    cuerpo = "\n".join(f"<!-- @@cap{i}@@ -->\n{leer(p).strip()}\n<!-- @@/cap{i}@@ -->" for i, p in enumerate(CAPS) if p.exists())
    html = PAT.sub(lambda m: m.group(1) + "\n" + cuerpo + "\n" + m.group(2), leer(INDEX))
    escribir(INDEX, html)
    def incrustar(m):                              # fuentes -> data URI
        b = (AQUI / m.group(1)).read_bytes()
        return "url(data:font/woff2;base64," + base64.b64encode(b).decode() + ")"
    escribir(SALIDA, re.sub(r"url\((assets/fuentes/[^)]+)\)", incrustar, html))
    n = len(re.findall(r'^<section class="slide', re.sub(r'<!--.*?-->', '', html, flags=re.S), re.M))
    print(f"{n} diapositivas -> {INDEX.name} y {SALIDA.name} ({SALIDA.stat().st_size//1024} KB)")

if __name__ == "__main__":
    main()

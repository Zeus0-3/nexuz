"""Genera la diapositiva «Referencias» (al final de capitulos/cap6.html) desde _compartido/referencias.bib.
Correr desde la raíz: python presentacion/generar_referencias.py   y luego   python presentacion/armar.py"""
import pathlib, re
RAIZ = pathlib.Path(__file__).resolve().parents[1]
BIB = RAIZ / "_compartido" / "referencias.bib"
CAP6 = RAIZ / "presentacion" / "capitulos" / "cap6.html"
CLAVES = ["prado2026", "rocchio1971", "carbonell1998", "salton1988", "rousseeuw1987", "priem2022"]
ACENTOS = {r"{\~a}": "ã", r"{\"a}": "ä", r"{\"e}": "ë", "{": "", "}": "", r"\&": "&amp;", "--": "–"}

def limpiar(t):
    for a, b in ACENTOS.items(): t = t.replace(a, b)
    return t.strip()

def entradas():
    txt = BIB.read_text(encoding="utf-8")
    for m in re.finditer(r"@\w+\{(\w+),(.*?)\n\}", txt, re.S):
        yield m.group(1), {k.lower(): v for k, v in re.findall(r"(\w+) = \{((?:[^{}]|\{[^{}]*\})*)\}", m.group(2))}

def linea(c):
    ap = [a.split(",")[0].strip() if "," in a else a.split()[-1] for a in c["author"].split(" and ")]
    autores = limpiar(ap[0] if len(ap) == 1 else ", ".join(ap[:-1]) + " y " + ap[-1])
    donde = c.get("journal") or c.get("booktitle") or ("arXiv" if c.get("archiveprefix") else "")
    doi = f' DOI {c["doi"]}.' if c.get("doi") else ""
    return f'{autores} ({c["year"]}). {limpiar(c["title"])}. <em>{limpiar(donde)}</em>.{doi}'

def main():
    bib = dict(entradas())
    items = "\n".join(f'    <li style="font-size:28px;margin:10px 0">{linea(bib[k])}</li>' for k in CLAVES)
    bloque = ('<!-- @@REFS@@ -->\n<section class="slide" data-title="Referencias" data-notes="Diapositiva de respaldo, generada desde _compartido/referencias.bib con presentacion/generar_referencias.py.">\n'
              '  <div class="eyebrow a">Referencias</div>\n  <ul class="a" style="--d:1">\n' + items + '\n  </ul>\n</section>\n<!-- @@/REFS@@ -->')
    t = CAP6.read_bytes().decode("utf-8")
    if "<!-- @@REFS@@ -->" in t:
        t = re.sub(r"<!-- @@REFS@@ -->.*?<!-- @@/REFS@@ -->", lambda m: bloque, t, flags=re.S)
    else:
        t = t.rstrip("\n") + "\n\n" + bloque + "\n"
    CAP6.write_bytes(t.encode("utf-8"))
    print("referencias:", len(CLAVES))

if __name__ == "__main__":
    main()

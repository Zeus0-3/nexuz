"""Copia cortinillas.json dentro de cortinilla.html (en el bloque <script id="datos">)."""
import re
from pathlib import Path

aqui = Path(__file__).parent
datos = (aqui / "cortinillas.json").read_text(encoding="utf-8").strip()
datos = datos.replace("</", "<\\/")  # evita cerrar el <script> por error
html = (aqui / "cortinilla.html").read_text(encoding="utf-8")
nuevo = re.sub(r"(<script id=\"datos\" type=\"application/json\">).*?(</script>)",
               lambda m: m.group(1) + "\n" + datos + "\n" + m.group(2), html, flags=re.S)
(aqui / "cortinilla.html").write_bytes(nuevo.encode("utf-8"))
print("listo:", len(datos), "caracteres incrustados")

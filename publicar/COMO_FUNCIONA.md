# publicar/ — sitio de GitHub Pages

- `armar_sitio.py` copia las piezas ya generadas a `_sitio/` (ignorado por git):
  portada (`portada.html` → `index.html`), demo (`web/` → `app/`), curso y manual (`_book` de Quarto),
  presentación HTML + animaciones, PDFs de informe y presentación en `pdf/`.
- Para cambiar qué entra: diccionarios `PIEZAS` y `ARCHIVOS` al inicio del script.
- Para cambiar la portada: `portada.html` (colores en `:root`, misma paleta que la app).

## Orden
```
quarto render libros/curso ; quarto render libros/manual ; quarto render informe
python presentacion/armar.py ; python presentacion/pdf.py
.venv/Scripts/python publicar/armar_sitio.py
python pruebas/revisar_sitio.py        # abre cada pieza en Edge; debe decir «sin errores»
```

## Subir (solo con el sí de Zeus)
Rama `gh-pages` con el contenido de `_sitio/` (Settings → Pages → rama gh-pages, carpeta raíz).
La demo se activa sola en `*.github.io`. Sitio esperado: `https://zeus0-3.github.io/nexuz/`.

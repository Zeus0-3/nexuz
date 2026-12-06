# Cortinilla de terminal

Pantalla negra de 1920×1080 (se escala a la ventana). Se teclea un comando en verde con cursor parpadeante,
debajo aparece el título grande (Atkinson Hyperlegible, 128 px) con su subtítulo, y todo se desvanece.

## Archivos
- `cortinilla.html`: la cortinilla. Fuentes de `../../web/fuentes/`.
- `cortinillas.json`: lista de `{id, comando, titulo, subtitulo}`: `cap0`…`cap6` (presentación) y `ep00`…`ep18` (curso).
- `incrustar.py`: copia el JSON dentro del HTML (porque `fetch` no funciona en `file://`).
- `capturas/`: pruebas con Playwright (msedge).

## Cómo se usa
Abre `cortinilla.html?id=cap3` (con `file://` o con servidor). Sin `id` usa la primera entrada.
- `window.CORTINILLA_MS`: duración total en ms (ya con el texto elegido).
- `window.CORTINILLA_FIN`: pasa a `true` cuando termina el desvanecido.
- `?sonido=1` activa un clic suave por tecla (por defecto está apagado).

## Qué se configura
- Textos: edita `cortinillas.json` y luego corre `python produccion/cortinillas/incrustar.py`
  (reemplaza el contenido de `<script id="datos">` en el HTML). Sin eso, `file://` sigue viendo el texto viejo.
- Tiempos: objeto `T` al inicio del script del HTML (inicio, tecla, pausa, aparece, sostiene, desvanece).
- Con `http://` se lee `cortinillas.json`; con `file://` o si falla, la copia incrustada.

## Notas
- Títulos de `ep11`, `ep17` y `ep18`: aún no hay `.qmd`; se usó «Sesiones y el flujo completo» (de
  `tutorial/ep11/explicaciones.json`) y «Evaluar» / «Publicar» (de los nombres de archivo en `_quarto.yml`). [supuesto] Ajústalos al escribir los capítulos.
- Los subtítulos de `cap0`…`cap6` son texto de apoyo propio; cámbialos si la presentación dice otra cosa.

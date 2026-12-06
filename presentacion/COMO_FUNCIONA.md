# Presentación de 10 minutos: cómo funciona

Patrón tomado de la presentación del museo (`Proyectos\presentacion final`): escenario fijo de 1920×1080 (`#stage`) que `fit()` escala a la ventana, y una `<section class="slide">` por diapositiva. Probado el 5-dic-2026 con una diapositiva de ejemplo.

## Archivos
| Archivo | Qué es |
|---|---|
| `index.html` | Motor: CSS, navegación, cortinillas, notas y reloj. Entre `<!-- @@CAPITULOS@@ -->` y `<!-- @@/CAPITULOS@@ -->` guarda los capítulos ya insertados. |
| `capitulos/cap0.html … cap6.html` | Un archivo por capítulo. **Aquí se escribe el contenido.** (`cap0.html` trae ahora una diapositiva de ejemplo; bórrala.) |
| `armar.py` | Inserta los capítulos en `index.html` (en orden) y crea `NexuZ_presentacion.html`, copia autocontenida con las fuentes incrustadas. |
| `pdf.py` | Exporta `NexuZ_presentacion.pdf` (una página por diapositiva, 1920×1080). |
| `assets/fuentes/` | Atkinson Hyperlegible 400/700 y JetBrains Mono 400/600 (copiadas de `web/fuentes/`). |

## Comandos (desde `presentacion\`)
```
python armar.py     # cada vez que cambies un capítulo
python pdf.py       # PDF de respaldo (usa la copia autocontenida; requiere Playwright y Edge)
```
Se abre `index.html` o `NexuZ_presentacion.html` con doble clic (mejor Edge/Chrome).

## Agregar una diapositiva
En el `capN.html` que toque:
```html
<section class="slide" data-title="Nombre en el índice" data-notes="Qué decir. [doc]/[probado]/[supuesto] si das un dato.">
  <div class="eyebrow a">Etiqueta</div>
  <h2 class="a" style="--d:1">Título con <em>acento</em></h2>
  <ul><li class="a" style="--d:2">Punto</li></ul>
</section>
```
Luego `python armar.py`. Clases: `.eyebrow` (etiqueta mono), `h2`, `p`, `ul/li`, `.card`, `pre`/`.mono` (terminal), `.cols` (columnas), `.tenue` (gris), `.a` (entra subiendo; `--d:N` = retraso N×0.4 s). Reglas de legibilidad: títulos ≥ 72 px (88 por defecto), cuerpo ≥ 40 px (44 por defecto).

## Cortinilla de terminal (inicio de cada capítulo)
Una sección con `data-comando` y `data-titulo`; el motor la llena sola (no pongas contenido dentro):
```html
<section class="slide" data-comando="nexuz --capitulo 2" data-titulo="Cómo <em>busca</em>" data-notes="…"></section>
```
Teclea el comando letra por letra (55 ms; se cambia en `teclear()`, `setInterval(...,55)`) y luego muestra el título. En el PDF sale ya terminada.

## Teclas
Flechas/espacio/Enter: avanzar y retroceder · clic (tercio izquierdo retrocede) · Home/End · **N** modo presentador (notas + reloj) · **T** reinicia el reloj · **O** índice de diapositivas · **F** pantalla completa. El número `n / total` sale abajo a la derecha; la URL guarda `#número`.

## Dónde cambiar colores y tamaños
Todo en el bloque `:root{…}` al inicio del `<style>` de `index.html`: `--bg` (#0e0f13), `--ac1` (#a78bfa), `--ac2` (#4fc1ff), `--texto`, `--tenue`, `--panel`, `--t-titulo` (88px), `--t-cuerpo` (44px), `--t-mini` (32px), `--margen`. La terminal se ajusta en la sección «cortinilla de terminal». Después corre `armar.py` para regenerar la copia autocontenida.

## Notas
- `armar.py` reescribe `index.html` entre los marcadores: no edites diapositivas dentro de él, edita `capitulos/`.
- Si falta un `capN.html`, simplemente se omite.
- El PDF se genera con `?pdf=1` (sin animaciones, cortinillas completas, sin notas ni número).
- Licencia: código GPL-3.0, contenidos CC BY-SA 4.0, © 2026 Zeus Neory López Flores.

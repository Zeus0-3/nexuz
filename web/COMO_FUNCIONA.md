# web/ — cómo funciona la interfaz (para Claude y para humanos)

La página es **una sola** (`index.html`) con seis pantallas `<section class="paso">`. `app.js` muestra una a la vez
con `mostrar(id, avance)`. Python hace todo el cálculo; la página solo pinta y pregunta (`pedir(ruta, datos)`).

## Cambiar el look (lo más común)
- **Colores, letra, tamaños, radios, sombras:** solo el bloque `:root` al inicio de `estilo.css`.
  - `--acento` morado NexuZ · `--acento-2` azul del degradado · `--si` verde · `--no` rojo · `--pago` morado de pago.
  - `--letra` Atkinson Hyperlegible (legible de lejos) · `--mono` JetBrains Mono (terminal y código) · `--tamano` base.
- **Fuentes:** archivos `.woff2` en `fuentes/` (licencia OFL). Funcionan sin internet.
- **Colores de los grupos (K-means):** arreglo `COLORES` al inicio de `app.js` (mapa 2D, opciones y grafo).

## Mapa pantalla → HTML → JS → ruta de Python
| Pantalla | `<section id>` | Funciones en `app.js` | Ruta del servidor (`v3/servidor.py`) | Python |
|---|---|---|---|---|
| Inicio (modos + historial) | `inicio` | `inicio`, `elegirModo`, `abrir` | `/historial`, `/abrir` | `sesion.historial`, `sesion.abrir` |
| Pregunta y filtros | `paso1` | `buscar` | `/nueva` | `sesion.nueva` → `fuentes/` |
| Espera (LLM) | `espera` | `enfoque(sinLlm)` | `/enfoque` | `flujo.enfoque` → `llm.py` |
| Enfoque + mapa 2D | `enfoque` | `pintarEnfoque`, `elegir` | `/elegir` | `flujo.elegir` |
| Tarjetas (3 rondas) | `tarjetas` | `pintarTarjetas`, `pintarTarjeta`, `mover`, `deshacer`, `terminarRonda` | `/ronda` | `flujo.ronda` → `aprender.rocchio` |
| Mapa de estudio | `resultado` | `resultado`, `pintarResultado`, `resaltar`, `exportar`, `bajarPng` | `/resultado`, `/exportar` | `flujo.resultado` → `conceptos.grafo`, `aprender.mmr`, `exportar.py` |

- Los chips de arriba (`#pasos span[data-paso]`) se encienden solos en `mostrar()`.
- Animación de tarjetas: clases `basura`, `queda`, `salta` en `#tarjeta` (`estilo.css`, sección «Tarjetas»).
- Grafo: `vis-network` (`lib/`). Opciones en `pintarResultado` (física `barnesHut`, `fit` al estabilizar).
  Los nexos entre conceptos los decide `v3/conceptos.py` (3 compañeros más fuertes por concepto).

## Modo demo (GitHub Pages)
- Se activa solo en `*.github.io` o con `?demo` en la dirección.
- `archivoDemo()` traduce cada ruta a un archivo de `demo/<sesión>/` (`enfoque`, `tarjetas1..3`, `resultado`).
- Se regenera con `python -m pruebas.grabar_demo` (usa `evaluacion/temas.json`).
- En el resultado, «Conceptos» y «Artículos» solo recortan lo ya calculado (40 conceptos, 10 artículos): `recortarDemo()`.

## Probar después de cualquier cambio
```
python pruebas/recorrido_app.py "agrivoltaic"        # recorrido completo; falla si hay errores en la consola
```
Capturas en `pruebas/salida/`. Con `--video --lento` graba el video para los tutoriales.

## Guía de la demo
Recorrido paso a paso que oscurece la página, ilumina el elemento señalado y dice dónde hacer clic.
- **Archivos:** `guia.js` (pasos y lógica) y `guia.css` (foco, tarjeta, manita, botón flotante). En `index.html`
  solo se agregaron su `<link>` y su `<script>` (después de `app.js`); `app.js` y `estilo.css` no cambian.
- **Editar los textos:** arreglo `PASOS` al inicio de `guia.js`, una lista por pantalla (`inicio`, `enfoque`,
  `tarjetas`, `resultado`). Cada paso: `titulo`, `texto` (admite `<b>`, `<kbd>`), `sel` (selector CSS del elemento
  señalado; sin `sel` o si no se ve, la tarjeta va centrada) y `clic: true` si el paso espera un clic en ese elemento.
  Para guiar otra pantalla basta agregar su `id` de `<section>` como llave.
- **Cómo se activa:** sola en modo demo (`DEMO` de `app.js`) o con `?guia` en la dirección. Un sondeo de 300 ms
  detecta qué `.paso` tiene la clase `activo` y abre la guía de esa pantalla la primera vez que aparece.
  Botón flotante «Guía» para reabrirla; «Saltar» o Esc la cierran; Enter/→ avanzan y ← regresa (en captura, para que
  la tarjeta de atrás no se mueva). «No volver a mostrar» se guarda en `localStorage` (`nexuz-guia-no`).
- **Ojo:** `guia.js` comparte el ámbito global con `app.js`; sus funciones llevan «Guia/Paso/Foco» en el nombre
  para no pisar las de la app (p. ej. `abrir`). Sus clases empiezan con `guia-` por lo mismo: la clase `clic` de
  `estilo.css` trae un `:hover` con `transform` que descoloca la tarjeta fija.
- **Colores y letras:** salen de `:root` en `estilo.css` (`--acento`, `--acento-2`, `--letra`, `--mono`).
  Respeta `prefers-reduced-motion`; en pantallas de ≤ 640 px la tarjeta va abajo a ancho completo.
- **Probar:** `python pruebas/probar_guia.py` (Python del sistema con Playwright + Edge, sin el backend). Sirve `web/`
  en un puerto libre, recorre guía y demo completas, revisa que el foco caiga sobre cada elemento y deja capturas
  `pruebas/salida/guia_*.png`. Falla si hay errores en la consola.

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

## Probar después de cualquier cambio
```
python pruebas/recorrido_app.py "agrivoltaic"        # recorrido completo; falla si hay errores en la consola
```
Capturas en `pruebas/salida/`. Con `--video --lento` graba el video para los tutoriales.

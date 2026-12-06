# Guía para Claude (léela primero)

NexuZ: app local que convierte una pregunta vaga en un mapa de estudio y una lista de lectura corta.
Proyecto final del curso de IA (IER-UNAM) de Zeus Neory López Flores. Entrega: 7 dic 2026, 16:00.
Plan vigente: `PLAN_FINAL.md` · decisiones: `DECISIONES.md` · avance: `PASOS.md`.

## Reglas (no negociables)
- **NexuZ filtra y acerca, no juzga** artículos. Una sola llamada al LLM por sesión, con respaldo sin LLM.
- **Código mínimo y creíble como de Zeus**: funciones cortas, comentarios breves en español, nada de clases
  innecesarias. Cuenta líneas antes de agregar.
- **Nada inventado**: solo números medidos (en `resultados/`); citas verificadas por DOI. Marcas [doc]/[probado]/[supuesto].
- Claves solo en `.env` (nunca en git). Todo local salvo las APIs. Nada se publica sin que Zeus confirme.
- Preguntas a Zeus: de una en una. Explicar el flujo en el chat antes de construir algo grande.
- Licencias: código GPL-3.0, contenidos CC BY-SA 4.0 (`NOTICE.md`).

## Mapa del repositorio
| Carpeta | Qué hace | Guía |
|---|---|---|
| `v3/` | backend: servidor, sesiones, flujo, LLM, aprender (Rocchio/MMR), conceptos, exportar, `fuentes/` | este archivo |
| `pasos/` | piezas reutilizadas de la v2: buscar, TF-IDF, K-means, explicar, métricas, clasificador | docstrings |
| `web/` | frontend (HTML/CSS/JS), fuentes, vis-network, `demo/` | `web/COMO_FUNCIONA.md` |
| `evaluacion/` | evaluación a ciegas de 5 temas | `evaluacion/LEEME.md` |
| `pruebas/` | recorrido en navegador (Playwright+Edge), grabar demo | docstrings |
| `produccion/` | animaciones, cortinillas, motor de recorrido de código, videos, presentación | `produccion/*/COMO_FUNCIONA.md` |
| `libros/`, `informe/` | Quarto: curso «NexuZ desde cero», manual e informe | `_quarto.yml` de cada uno |
| `publicar/` | arma el sitio de GitHub Pages en `_sitio/` (portada, demo, libros, presentación, PDFs) | `publicar/COMO_FUNCIONA.md` |

## Cómo correr
```
NexuZ.bat                                   # app (http://127.0.0.1:8000)
.venv\Scripts\python -m v3.pruebas_aprender # pruebas sin red
python pruebas/recorrido_app.py "agrivoltaic"   # recorrido completo en navegador (Python del sistema con Playwright)
.venv\Scripts\python -m evaluacion.pozos    # pozos de evaluación
.venv\Scripts\python -m evaluacion.metricas # métricas con las respuestas
.venv\Scripts\python -m pruebas.grabar_demo # demo para Pages
.venv\Scripts\python publicar\armar_sitio.py  # sitio completo en _sitio/
python pruebas/revisar_sitio.py             # revisa el sitio en Edge
```

## Trampas conocidas
- En Windows, `.venv\Scripts\python.exe` lanza un proceso hijo: `terminate()` no siempre lo cierra.
- `Path.write_text` en Windows escribe CRLF: el repo usa LF (`write_bytes` o `newline=""`).
- Los id de sesión son la hora al segundo: no crear dos sesiones en el mismo segundo.
- Playwright: usar `channel="msedge"` (no hay Chromium descargado).

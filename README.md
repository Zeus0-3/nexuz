# NexuZ

NexuZ convierte una pregunta vaga en una lista de lectura corta. Busca en OpenAlex (y, si lo activas, en DOAB, DOAJ o en fuentes de pago con tu clave), agrupa lo que encuentra y te deja elegir con tarjetas.
**NexuZ filtra y acerca: no juzga si un artículo es bueno.**
Proyecto final del curso de Inteligencia Artificial (IER-UNAM), entrega el 7 dic 2026.

## Flujo por pasos
1. **Pregunta**: escribes el tema y eliges el modo (Estudiante o Científico), el tipo (artículos, libros o tesis), los filtros y la intención.
2. **Búsqueda** (cada búsqueda queda en `datos/registro.csv`): se piden unos 100 registros a OpenAlex. La caché queda en `datos/cache/` para no gastar saldo dos veces.
3. **Enfoque**: limpieza y TF-IDF, luego K-means con k elegido por silhouette. Los grupos reciben nombre y se dibujan en un mapa 2D. Una sola llamada al LLM local propone la pregunta acotada. Si no hay LLM, o si pulsas "Seguir sin LLM", se usa un respaldo sin LLM.
4. **Tarjetas**: 3 rondas. La 1 es un pozo ciego para evaluar. Las otras dos reordenan con Rocchio según lo que dejaste o tiraste. Teclas: → me lo quedo, ← basura, ↑ saltar, ↓ deshacer.
5. **Resultado**: un grafo de conceptos y una lista diversa (MMR), cada artículo con su "por qué leerlo". Insignia **verde** = acceso abierto y **morada** = de pago/premium.
6. **Exportar**: `.md`, `.bib`, `.ris` (Zotero/Mendeley) y `.png` del grafo. La sesión se guarda en `datos/sesiones/` y se puede retomar desde el historial.

## Capturas
![Inicio](libros/manual/imagenes/01_inicio.png)
![Mapa de estudio](libros/manual/imagenes/06_resultado.png)

## Instalación
Resumen (detalle en [docs/INSTALAR.md](docs/INSTALAR.md)):
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```
Opcionales: la clave gratuita de OpenAlex en `.env` (copia `.env.example`) y Ollama para el LLM local.

## Uso
Doble clic en `NexuZ.bat`. Se abre `http://127.0.0.1:8000` en el navegador. Ctrl+C en la ventana negra cierra NexuZ.

## Estructura
| Carpeta / archivo | Qué hace |
|---|---|
| `NexuZ.bat` | Activa `.venv` y arranca `v3.servidor` |
| `v3/servidor.py` | Servidor local (http.server) con las rutas de cada paso |
| `v3/sesion.py` | Crea, guarda y lista sesiones |
| `v3/flujo.py` | Enfoque, tarjetas, rondas, resultado y exportar |
| `v3/aprender.py` | Pozo ciego y etiquetas para evaluar |
| `v3/conceptos.py` | Grafo de conceptos |
| `v3/llm.py` | La única llamada al LLM y su respaldo |
| `v3/exportar.py` | Escribe `.md` y `.bib` |
| `v3/fuentes/` | OpenAlex, DOAB y DOAJ |
| `v3/fuentes/pago/` | ScienceDirect, Springer, IEEE y WoS: apagadas sin clave (ver [docs/FUENTES_DE_PAGO.md](docs/FUENTES_DE_PAGO.md)) |
| `pasos/` | Pasos de la v2 que se reutilizan: TF-IDF, K-means, explicar, métricas y clasificador |
| `web/` | `index.html`, `app.js`, `estilo.css` y `lib/vis-network` |
| `datos/` | Caché, sesiones y etiquetas (no se suben) |
| `nexuz.py`, `evaluar.py` | La v2, que todavía se puede correr |

## De dónde sale cada técnica
- **TF-IDF**: Salton, G. y Buckley, C. (1988). *Term-weighting approaches in automatic text retrieval*. Information Processing & Management 24(5). Se usa con `TfidfVectorizer` de scikit-learn. [doc]
- **K-means**: MacQueen, J. (1967). *Some methods for classification and analysis of multivariate observations*. 5th Berkeley Symposium. Se usa con `KMeans` de scikit-learn. [doc]
- **Silhouette**: Rousseeuw, P. J. (1987). *Silhouettes: a graphical aid to the interpretation and validation of cluster analysis*. J. Comput. Appl. Math. 20. Sirve para elegir k. [doc]
- **Rocchio**: Rocchio, J. J. (1971). *Relevance feedback in information retrieval*. En *The SMART Retrieval System*, Prentice-Hall. [doc]
- **MMR**: Carbonell, J. y Goldstein, J. (1998). *The use of MMR, diversity-based reranking for reordering documents and producing summaries*. SIGIR '98. [doc]
- **LLM local**: Ollama con `qwen3.5:9b` (instalado). Hace una sola llamada por sesión y tiene respaldo sin LLM. [probado: el respaldo sí; la ruta con LLM desde el servidor aún no]
- **Métricas**: P@10 y nDCG@10 (Järvelin y Kekäläinen, 2002, ACM TOIS 20(4)) sobre el pozo ciego. [doc]

## Datos y licencias
- Código: licencia **GPL-3.0** (ver `LICENSE`): si modificas y compartes, da crédito al autor y deja tu versión abierta.
- Libros, informe, guiones, videos y figuras: **CC BY-SA 4.0** (ver `NOTICE.md`).
- Metadatos de OpenAlex: CC0. [doc]
- Fuentes de pago: solo con la clave propia del usuario y bajo sus términos.

## Material del proyecto
- Curso **«NexuZ desde cero»** (libro + videos): `libros/curso/`.
- **Manual** de uso: `libros/manual/`.
- **Informe** para el profesor: `informe/`.
- **Presentación** de 10 minutos: `presentacion/`.
- **Evaluación a ciegas**: `evaluacion/` (ver `evaluacion/LEEME.md`).
- Guía para modificar todo con Claude: `GUIA_PARA_CLAUDE.md`.

## En línea
- **Sitio del proyecto:** https://zeus0-3.github.io/nexuz/ (demo con sesiones ya calculadas, curso, manual, presentación y PDFs).
- La demo en línea no busca: para tus propios temas instala NexuZ en tu PC (ver el Manual).
- El sitio se arma con `publicar/armar_sitio.py` y vive en la rama `gh-pages` (ver `publicar/COMO_FUNCIONA.md`).

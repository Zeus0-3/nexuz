# NexuZ: recta final en 24 horas (5 → 7 dic 2026)

## Contexto
NexuZ es el proyecto final del curso de IA (Antonio del Río, IER-UNAM). Nació de una necesidad real: las búsquedas bibliográficas se hacían cada vez más largas (cubículo de Alberto, base de conocimiento, museo). Se juntó con lo visto en clase (TF-IDF, K-means, aprendizaje supervisado y LLM local) y con los proyectos de automatización de Zeus. La app **filtra y acerca, no juzga**:
- pregunta;
- búsqueda en OpenAlex;
- grupos con K-means;
- tarjetas con Rocchio;
- grafo de conceptos y lista con MMR;
- exportar.

El código v3 (unas 1,085 líneas) está escrito y probado sin red desde el 24 de noviembre. Hasta hoy no existe nada de la entrega.

**Fecha límite:** lunes 7 dic, 16:00 (CDMX), sin entregas tarde. Lo obligatorio son el **documento PDF** y la **presentación PDF de 10 minutos**. Todo lo demás es extra y no puede poner en riesgo eso.

## Decisiones tomadas (5 dic)
- Claude escribe los borradores (documento, libros, guiones) y Zeus los corrige.
- **GitHub:**
  - un repositorio público con la app completa para correr en la PC (doble clic en `NexuZ.bat`);
  - en GitHub Pages: los dos libros, una **demo navegable con sesiones precalculadas** y la **página para calificar a ciegas**.
- **Lenguajes:** Python atrás (http.server, scikit-learn) y HTML/CSS/JavaScript adelante. Nada de Java.
- **Licencias:** **GPL-3.0** para el código (sustituye la MIT actual) y **CC BY-SA 4.0** para los libros, videos y figuras.
- **Videos:** la voz es de Zeus, leyendo guiones cortos. Claude graba la app con Playwright y monta todo con ffmpeg: cortinillas de terminal, títulos y subtítulos.
- **Documento del profesor:** un informe corto en Quarto, de 10 a 14 páginas. Reusa las mismas piezas de texto, tablas y figuras que los libros.
- **Evaluación:** 5 temas, cada uno con su evaluador, calificados a ciegas.

  | Tema | Evaluador | Consulta candidata | Resultados en OpenAlex |
  |---|---|---|---|
  | Intercambiadores de calor tierra-aire (geotermia) | Amigo | `"earth-to-air heat exchanger" OR "earth-air heat exchanger"` | 421 |
  | Eólica | Otra persona | por acotar con el evaluador | `"wind energy"`: 34,642 |
  | Disconfort térmico (base de conocimiento) | Otra persona | `"thermal discomfort" AND office` | 123 |
  | IA | Zeus | por definir (`"large language model" AND "literature review"`) | 1,754 |
  | Secado solar de pigmentos | Otra persona | por ampliar (`pigment OR colorant OR dye`) | `"solar drying" AND pigment`: 22 |

- **Polaris** (Prado, Vanos y Rosales Chavez, 2026, *SoftwareX* 36:103024, CC BY; repositorio MIT, en R) se usa así:
  - como trabajo relacionado: «Polaris recupera; NexuZ filtra y prioriza»;
  - su validación de conteos API contra web se repite con NexuZ;
  - de él salen el registro de búsquedas, la exportación RIS y la estructura del manual.
  - No se copia su código.

## Herramientas disponibles (revisado)
- **Instaladas:** git 2.55, Quarto 1.10 (trae pandoc), ffmpeg 9.1, Node 24, Python 3.12 y el `.venv` de 3.14 con sklearn, httpx y ollama. El LaTeX ya compiló `espacio_nexuz`.
- **No instaladas:** gh, OBS, manim y Java.
- **Para publicar:** se usa git con el administrador de credenciales, como en el museo (`zeus0-3.github.io`).

## Estructura del repositorio (raíz = `Proyecto_Final_Antonio_del_Rio/NexuZ/`)
- **Se queda igual:** `v3/`, `web/`, `pasos/` (v3 reusa paso1, 2, 3, 4, 6 y 7), `NexuZ.bat`, `requirements.txt` y `README.md` (se reescribe).
- **Nuevo:**
  - `evaluacion/`: generador de pozos, página `calificar.html` y script de métricas;
  - `demo/`: respuestas grabadas;
  - `libros/como-se-arma/`, `libros/manual/` e `informe/`, todos en Quarto;
  - `presentacion/` y `videos/`: guiones y montaje;
  - `PASOS.md` y `DECISIONES.md`, como en `presentacion final`.
- **Fuera del repositorio** (se revisa `.gitignore`): `.env`, `.venv`, `datos/cache`, `datos/sesiones`, `respaldo_v1/` y `__pycache__`.
- **Commits:** git local con un commit por paso. Se sube a GitHub solo cuando Zeus lo confirme, porque hacerlo publica.

## Cambios de código (≤ 150 líneas nuevas, se cuentan antes de escribir)
1. **Licencia:** `LICENSE` pasa a GPL-3.0 y se agrega un `NOTICE` con autor y créditos (Polaris, OpenAlex CC0, vis-network).
2. **Registro de búsquedas:** en `pedir()` de `v3/fuentes/__init__.py` se escribe una fila en `datos/registro.csv` con fecha, fuente, consulta, total y estado. ~10 líneas.
3. **RIS:** en `v3/exportar.py`, junto al `.bib`. ~15 líneas.
4. **Pozos para evaluar:** `evaluacion/pozos.py` corre el flujo sin servidor (`flujo.enfoque` → `flujo.elegir`) para cada tema.
   - Reusa `pasos/paso6_metricas.ordenes` y `guardar_pozo`.
   - Escribe un JSON por tema, revuelto y sin decir qué sistema trajo cada artículo.
   - ~30 líneas.
5. **`evaluacion/calificar.html`:** un solo archivo que funciona sin instalar nada.
   - Muestra tarjetas con título, resumen y año, y botones Sí/No.
   - Descarga un CSV para mandarlo por WhatsApp o correo.
   - ~80 líneas.
6. **`evaluacion/metricas.py`:**
   - lee los CSV;
   - calcula P@10 y nDCG@10 por tema y por sistema (palabras clave, OpenAlex, NexuZ) con `p_en_10` y `ndcg_en_10`;
   - corre el clasificador de `paso7`;
   - hace la validación de conteos API contra web, como Polaris;
   - deja tablas y figuras en `resultados/`.
7. **Demo estática:** el único `fetch` está en `web/app.js:12`. Se agrega un interruptor: en `github.io` lee `demo/<tema>/<paso>.json`, grabadas de un recorrido real, con el aviso «resultados precalculados». ~25 líneas en JS y ~20 en Python.
8. **Interfaz de lujo:** se rediseña `web/estilo.css` (tipografía, tarjetas, transiciones) sin tocar la lógica.

## Libros y documento (Quarto, con piezas compartidas en `_compartido/`)
- **Libro A, «Cómo se arma»**, en HTML, PDF y epub, con `code-copy`, callouts «qué hace cada parte» y videos de YouTube incrustados. Capítulos:
  - motivación e inspiración;
  - revisión bibliográfica, hecha con la propia NexuZ y con citas verificadas por DOI;
  - datos de OpenAlex;
  - texto y TF-IDF;
  - K-means;
  - tarjetas y Rocchio;
  - grafo y MMR;
  - LLM local;
  - frontend y backend;
  - evaluación;
  - publicar.
  - Reusa el diccionario y los conceptos de `espacio_nexuz/secciones/` y las figuras de `presentacion_nexuz/figuras.py`.
- **Libro B, «Manual»**, con la estructura del manual de Polaris: qué es, para quién, instalar, arrancar, cada paso con capturas, exportar, limitaciones y cómo citar.
- **Informe para el profesor** (PDF): portada, introducción, objetivo, alcance, metodología, resultados, limitaciones, conclusiones, referencias y un anexo de instalación. Sigue el diseño de `espacio_nexuz/secciones/00_entrega.tex`.
  - **Regla:** solo entran números medidos que estén en `resultados/`.
- **Agentes:** los capítulos se escriben con agentes en paralelo, cada uno con solo su parte. Al final hay un integrador.

## Presentación y videos
- **Presentación de 10 minutos**, de 12 a 14 láminas.
  - Cada etapa es un capítulo, con cortinillas de terminal (efecto máquina de escribir) y tipografía grande y legible.
  - Reusa el estilo de `Documents/Proyectos/presentacion final/03_presentacion`.
  - El PDF se exporta con Playwright.
  - La demostración en vivo tiene un video de respaldo.
- **Guiones** por capítulo, de 1 a 2 minutos cada uno, para que Zeus grabe su voz.
- **Videos:**
  - primero, una demostración completa de unos 3 minutos y un tráiler de unos 60 segundos;
  - después, si da tiempo, los capítulos.
  - Zeus los sube a YouTube y los enlaces se ponen en los libros.
- **Chuleta de preguntas probables:** por qué TF-IDF y no embeddings, silhouette baja, un solo evaluador por tema, sesgo de OpenAlex, por qué una sola llamada al LLM, qué aporta frente a Polaris o Google Scholar. Lleva tablas y datos a la mano.

## Guion maestro: «NexuZ, de una pregunta vaga a un mapa de estudio»
Es una sola historia en 7 capítulos. Cada capítulo sirve para tres cosas:
- una parte de la presentación;
- un video corto;
- un capítulo del Libro A.

Cada capítulo abre con una cortinilla de terminal; por ejemplo, la del capítulo 3 escribe `$ nexuz capitulo 3 --como-piensa`.

| Cap. | Tiempo | Qué se cuenta | Qué se ve |
|---|---|---|---|
| 0 Apertura | 0:00–0:30 | El dolor: miles de resultados. «¿Y ahora qué leo?» | La terminal teclea una búsqueda y el contador sube a 12,000 |
| 1 La necesidad | 0:30–1:30 | Tus revisiones que crecían (cubículo, base de conocimiento, museo). Polaris resuelve recuperar; falta filtrar | Línea de tiempo de tus proyectos y una cita de Polaris |
| 2 La idea | 1:30–2:30 | Objetivo, alcance, motivación. «Filtra y acerca, no juzga» | El flujo de 6 pasos se dibuja |
| 3 Cómo piensa | 2:30–5:00 | TF-IDF, K-means (silhouette honesta), Rocchio, MMR y una sola llamada al LLM | Animaciones: la matriz se llena, los puntos van a sus centros, la flecha de la consulta se mueve, la lista elige sin repetir |
| 4 Demostración | 5:00–7:00 | Recorrido real en un tema | En vivo, con video de respaldo |
| 5 ¿Funciona? | 7:00–8:30 | 5 temas y 5 expertos a ciegas: P@10 y nDCG@10 frente a palabras clave y OpenAlex, más la validación de conteos | Tabla y gráfica con números medidos |
| 6 Límites y cierre | 8:30–10:00 | Límites honestos; código abierto GPL, libros y QR | La terminal teclea `$ nexuz --gracias` |

- **Tipografía:**
  - Atkinson Hyperlegible o Inter para el texto, tamaño grande;
  - JetBrains Mono para la terminal y el código;
  - fondo oscuro tipo Obsidian.
- **Herramientas:**
  - animaciones en HTML/CSS/JS, grabadas con Playwright;
  - montaje con ffmpeg (cortinillas, voz y subtítulos quemados);
  - figuras con matplotlib;
  - Quarto;
  - la voz de Zeus, grabada con el celular.

## Curso en YouTube = Libro A: «NexuZ desde cero» (decidido el 5 dic)
Está pensado para alguien que no sabe nada de programación y debe sentirse acompañado paso a paso. Sigue la línea de tiempo real de la construcción, desde el principio.

**Cada episodio tiene seis partes:**
1. una introducción a la tecnología («Python es un lenguaje de programación que…»);
2. para qué la usamos aquí, en concreto;
3. **cada línea de código: qué hace, para qué sirve y qué resultado da**, con la salida real en pantalla;
4. un resumen;
5. un ejercicio;
6. el enlace al código.

| Ep. | Tema | Archivos |
|---|---|---|
| 00 | Bienvenida: qué vamos a construir (demostración final) | — |
| 01 | Herramientas: qué es Python, la terminal, VS Code, venv y pip | `requirements.txt`, `NexuZ.bat` |
| 02 | Conseguir las APIs: clave gratuita de OpenAlex, `.env` y por qué la clave nunca se sube; Ollama y su modelo | `.env.example` |
| 03 | Primera búsqueda en OpenAlex: httpx, parámetros, JSON y cómo se reconstruye el resumen | `pasos/paso1_buscar.py`, `v3/fuentes/openalex.py` |
| 04 | Caché, cuota agotada (429) y varias fuentes | `v3/fuentes/__init__.py` |
| 05 | Limpiar texto y TF-IDF: qué es scikit-learn | `pasos/paso2_limpiar.py` |
| 06 | K-means, silhouette y mapa 2D | `pasos/paso3_agrupar.py` |
| 07 | «Por qué apareció» cada artículo | `pasos/paso4_explicar.py` |
| 08 | LLM local: una llamada, esquema JSON y respaldo | `v3/llm.py` |
| 09 | Tarjetas y Rocchio | `v3/aprender.py` |
| 10 | Grafo de conceptos y MMR | `v3/conceptos.py`, `v3/aprender.py` |
| 11 | Sesiones y el flujo completo | `v3/sesion.py`, `v3/flujo.py` |
| 12 | Backend: qué es un servidor, rutas y JSON | `v3/servidor.py` |
| 13 | Frontend I: qué es HTML | `web/index.html` |
| 14 | Frontend II: CSS y la interfaz de lujo | `web/estilo.css` |
| 15 | Frontend III: JavaScript, fetch, teclas y vis-network | `web/app.js` |
| 16 | Exportar a md, bib y ris | `v3/exportar.py` |
| 17 | Evaluar: P@10, nDCG@10, clasificador y la página para calificar | `pasos/paso6_metricas.py`, `paso7`, `evaluacion/` |
| 18 | Publicar: git, GitHub, licencia GPL, Pages y Quarto | — |

**Una sola fuente de verdad por episodio,** en `produccion/tutorial/epNN/`:
- `guion.md`;
- `explicaciones.json`, con número de línea, qué hace, para qué sirve y resultado;
- `salida.txt`, la salida real capturada al correr el código.

De esa fuente salen dos cosas:
- el capítulo del libro, con las anotaciones de código de Quarto;
- el video, hecho con el motor `produccion/recorrido_codigo/`: una página HTML que ilumina línea por línea, con un panel «qué hace» y otro «resultado». Playwright la graba, con la cortinilla de terminal al principio y la voz de Zeus.

**Bucles de calidad por episodio:**
1. el escritor redacta;
2. un verificador corre el código y comprueba que cada explicación coincida con la línea real y con su salida;
3. un «lector novato» marca lo que no se entiende;
4. se corrige.

**Congelar el código:** los episodios citan líneas exactas. Por eso la fase 1 (app e interfaz) cierra con una etiqueta de git `v1.0-codigo`, y los tutoriales se escriben sobre esa versión.

**Riesgo de tiempo:** 19 episodios con voz no caben en 24 horas.
- Primero se graban con la voz de Zeus el 00, 01, 02, 05, 06 y 09.
- Los demás se publican como capítulo del libro y video con subtítulos, y la voz se agrega después.
- Para la entrega bastan la presentación y el informe.

## Dónde vive todo el código (para que Claude lo modifique después)
- `NexuZ/GUIA_PARA_CLAUDE.md` es el índice de entrada. Dice qué carpeta hace qué, cómo se corre cada cosa y qué reglas hay (código mínimo, nada inventado, filtra y no juzga).
- `web/COMO_FUNCIONA.md` explica cada pantalla con su archivo y función. Los colores, fuentes y tamaños quedan como variables CSS en un solo bloque, más `web/tema.json` si se necesita. Así cambiar la interfaz es editar un solo lugar.
- `produccion/` lleva su propio `COMO_FUNCIONA.md` en cada carpeta:
  - `animaciones/`: cada concepto en un HTML, más el script que lo graba;
  - `cortinillas/`: la terminal con efecto máquina de escribir, cuyo texto se configura en un JSON;
  - `videos/`: guiones `.md`, `armar.py` o `armar.js` con ffmpeg y los subtítulos `.srt`;
  - `presentacion/`.
- Los scripts del scratchpad se pasan al repositorio. Nada importante queda fuera.

## Orquestación con agentes
- **Director:** Opus, con el índice. Reparte las piezas, revisa e integra.
- **Trabajadores:** Sonnet. Cada uno recibe solo su pieza y un documento de reglas común.
- **Revisores:** también Sonnet. Revisan las citas por DOI, que los números coincidan con `resultados/` y que el código copiable corra.
- **Integradores:** uno por grupo. Solo juntan las salidas.

| Grupo | Piezas (1 agente por pieza) | Agentes sugeridos |
|---|---|---|
| App e interfaz | pantallas (inicio, pregunta, enfoque, tarjetas, resultado, exportar), demo estática, RIS y registro, `calificar.html`, pruebas Playwright | ~10 |
| Informe | 9 secciones y anexo | ~10 |
| Curso / Libro A | 19 episodios (escritor + verificador + lector novato en bucle) y el motor `recorrido_codigo` | ~20 |
| Libro B, manual | 8 secciones y capturas | ~8 |
| Presentación y chuleta | 7 capítulos, chuleta y exportar PDF | ~9 |
| Videos y animaciones | 5 animaciones de concepto, cortinillas, 7 guiones, montaje y subtítulos | ~15 |
| Revisión transversal | citas, números, código y ortografía | ~6 |

- En total son unos 70 agentes. Zeus pidió unos 20 por grupo. La recomendación es **1 agente por pieza real**, porque si hay más agentes que piezas se duplica trabajo y se gasta saldo sin ganar calidad. Si Zeus lo quiere, se sube a 20 por grupo agregando revisores.
- **Fases** (cada una arranca cuando la anterior entrega):
  - **F1**, app y evaluación: es lo que bloquea a los evaluadores;
  - **F2**, contenido en paralelo: libros, informe, guiones y animaciones;
  - **F3**, cuando llegan los CSV: resultados al informe, la presentación y el capítulo 5;
  - **F4**, cuando Zeus graba su voz: montaje de los videos.

## Orden de trabajo (la evaluación va primero porque depende de otras personas)
| # | Bloque | Quién | ~h |
|---|---|---|---|
| 0 | git local, `PASOS.md`/`DECISIONES.md`, licencias, revisión de `.gitignore` | Claude | 1 |
| 1 | **Evaluación:** cerrar las 5 consultas, generar pozos, hacer `calificar.html` y **mandar los archivos a los evaluadores** | Zeus + Claude | 3 |
| 2 | Probar la app en Chrome con Playwright, corregir, interfaz de lujo, RIS, registro y conteos | Claude | 3 |
| 3 | Demo estática; subir el repositorio y Pages, con confirmación de Zeus | Claude | 2 |
| 4 | Libros e informe en borrador (agentes en paralelo) | Claude | 4 |
| 5 | Llegan los CSV, se calculan métricas y figuras y se ponen en el informe | Claude | 2 |
| 6 | Presentación, guiones y chuleta | Claude, Zeus revisa | 3 |
| 7 | Zeus graba la voz; Claude graba y monta los videos | Zeus + Claude | 3 |
| 8 | Ensayo, PDF finales y entrega (meta: lunes a mediodía) | Zeus | 2 |

**Qué se recorta primero si hay atraso, en este orden:**
1. los videos por capítulo;
2. el epub;
3. el Libro B (se junta con el A);
4. la demo estática.

**Nunca se recortan:** el informe PDF, la presentación PDF y la evaluación.

## Pendientes que se resuelven al ejecutar (una pregunta a la vez)
- La consulta exacta de eólica (subtema del evaluador), de IA y de pigmentos (ampliarla o aceptar menos de 100).
- Qué enfoque se elige en cada tema para armar el pozo: la etiqueta de grupo que elija Zeus o el evaluador.
- Los nombres de los evaluadores para los créditos y el nombre del repositorio (sugerido `zeus0-3/nexuz`).

## Verificación
- **Pruebas sin red:** `v3/pruebas_aprender.py`, con Rocchio y MMR sobre vectores pequeños.
- **Recorrido completo en Chrome con Playwright,** en los modos Estudiante y Científico, con el LLM y sin él. Debe terminar sin errores en la consola. El mismo recorrido graba los videos y las capturas.
- **Aviso de saldo agotado,** con un 429 simulado.
- **`calificar.html`:** abrirlo sin red, calificar y confirmar que el CSV descargado lo lee `metricas.py`.
- **Quarto:** `quarto render` de los dos libros y del informe sin errores, en HTML, PDF y epub. Hay que revisar que el informe tenga las seis secciones.
- **Antes de subir:** buscar claves en el repositorio (`.env`, `api_key`) y abrir la demo en Pages desde el navegador.

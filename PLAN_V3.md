# NexuZ v3: plan final (17 nov 2026)

## Contexto
Zeus probó la v2 (servidor mínimo y una página con todo junto) y no le gustó por tres razones:
- Muestra demasiados artículos, y así es imposible leerlos.
- La página no tiene orden.
- Cuando OpenAlex agotó su saldo diario, la página se quedó congelada.

Le gustaron el refinamiento, las tarjetas para descartar o quedarse con un artículo y el mapa de artículos.

La visión es convertir una pregunta vaga en un **mapa de estudio** (grafo de conceptos) y una **lista de lectura acotada**. NexuZ aprende dentro de la sesión con lo que el usuario deja o tira. **NexuZ filtra y acerca la información: no juzga artículos ni da respuestas.**

Reglas que se mantienen:
- Código mínimo y creíble como de Zeus. Se usan bibliotecas siempre que ahorren código, y se sabe de dónde sale cada cosa.
- Todo es local, salvo la consulta a las APIs.
- Nada inventado. Lo que genera el LLM se marca como tal.

## Recorrido (página por pasos, estilo oscuro tipo Obsidian, barra de progreso)
- **Arranque:** doble clic en `NexuZ.bat`, que activa el `.venv`, corre `python nexuz.py` y abre el navegador.
- **Inicio:** dos tarjetas grandes, "Estudiante: ¿Qué estudiamos hoy?" y "Científico: ¿Qué investigamos hoy?". Debajo, el historial con la pregunta y la fecha de cada sesión. Una sesión cortada continúa donde iba.

1. **Pregunta y filtros.** El usuario escribe su pregunta y elige una fuente por sesión: artículos (OpenAlex), libros (DOAB) o revistas (DOAJ).
   - Filtros: años, idioma, país o región y acceso abierto.
   - Modo Estudiante: intención y nivel.
     - Intenciones: entender el tema (prioriza introduction, overview, tutorial; revisiones y libros), una fórmula o método (equation, model, derivation, method) o ejemplos y aplicaciones (case study, application, example).
     - Niveles: empiezo de cero (revisiones y libros primero), sé lo básico o quiero profundizar (artículos originales).
   - Modo Científico: intención.
     - ¿Alguien ya lo hizo? Revisiones y más citados, ordenados por citas.
     - ¿Cómo lo hicieron? Solo artículos originales. Prioriza experimental, setup, measured, simulation y model.
     - Validar mi método. El método del usuario se agrega a la consulta. Prioriza validation, comparison, accuracy y error.
   - Se busca tal cual lo escribe el usuario. Si llega poco, un aviso sugiere escribir en inglés.
   - Avanza con **Siguiente**.
2. **Enfoque.** Búsqueda amplia de unos 100 documentos, TF-IDF y K-means de 3 a 6 grupos. Se muestra el mapa 2D de puntos coloreado por grupo.
   - **Única llamada al LLM** (Ollama, salida JSON de forma fija que Python valida): redacta la pregunta "¿qué enfoque te interesa?" con esos grupos como opciones, y la consulta acotada de cada opción.
   - Mientras piensa, sale una pantalla de espera con un botón "seguir sin LLM". Sin LLM, la pregunta es fija y usa las etiquetas de los grupos.
   - Solo se aceptan las opciones, sin respuesta libre.
3. **Tarjetas, ronda 1.** Es el pozo a ciegas: el top 10 de palabras clave, OpenAlex y NexuZ, revuelto, unas 20 tarjetas.
   - Cada tarjeta muestra título, resumen, año, tipo y fuente. "Por qué apareció" no se muestra en esta ronda a ciegas.
   - Se mueven a Basura o a Me lo quedo con botones, flechas del teclado o arrastrándolas, con animación. También hay **Saltar** y **Deshacer**.
   - Esas etiquetas son las de P@10 y nDCG@10.
4. **Rondas 2 y 3.** **Rocchio** acerca la consulta a lo que el usuario dejó y la aleja de lo que tiró. Se reordenan los mismos 100 documentos, sin gastar saldo, y salen 10 tarjetas por ronda, como máximo 3 rondas.
   - Python arma el aviso "dejaste X, tiraste Y" con la media de las tarjetas que dejó menos la media de las que tiró.
   - Los términos de una intención entran en el vector de la consulta con peso menor, con la misma operación que Rocchio.
5. **Resultado.** El grafo va a la izquierda y la lista de lectura a la derecha.
   - **Grafo (vis-network, nexos como en Obsidian), hecho con los documentos que el usuario dejó:**
     - deslizador de 10 a 40 conceptos;
     - tamaño = en cuántos de esos documentos aparece el concepto;
     - nexo de la pregunta central a cada concepto, más corto cuanto más se repite, así que lo básico queda cerca del centro;
     - nexo entre conceptos = "se estudian juntos", solo si comparten varios documentos, con grosor = cuántos comparten y la etiqueta "juntos en N" al pasar el mouse;
     - color = grupo de K-means;
     - clic en un concepto = se iluminan sus nexos y en la lista se resaltan los artículos que lo tienen.
   - **Lista de lectura (MMR):** relevante y sin repetirse. Su tamaño N se elige con un selector. Cada artículo lleva su "por qué leerlo" con los términos que aporta, calculado por Python.
6. **Exportar.** Markdown para Obsidian, BibTeX y PNG del grafo. La sesión queda en el historial.

## Descartado
- Tiempo de lectura: muchos documentos no traen páginas.
- "Probar mi hipótesis": NexuZ no juzga artículos.
- Más llamadas al LLM.
- Respuesta libre en el enfoque.
- Interfaz bilingüe.
- Arrastrar varias fuentes a la vez.

## Técnica y archivos
- **Bibliotecas:**
  - pyalex para OpenAlex: paginación, resumen ya reconstruido y filtros;
  - la biblioteca oficial `ollama`, con `format=` y un esquema JSON;
  - scikit-learn;
  - vis-network guardada en `web/`, para que funcione sin internet;
  - el servidor `http.server` de la v2.
- **Modelos:**
  - qwen3.5:9b para el modo cuidadoso, que ya está instalado;
  - Gemma 3 4B (unos 3.3 GB) para el modo rápido. Se descarga solo después de confirmar el nombre y el tamaño con Zeus.
  - La página avisa que un modelo chico puede equivocarse.
- **Se reutiliza de la v2 (`NexuZ/pasos/`):**
  - `paso2_limpiar` (TF-IDF);
  - `paso3_agrupar` (terminos_consulta, sin_consulta, elegir_k, nombrar_grupos, mapa_2d);
  - `paso4_explicar` (aportes por término);
  - `paso6_metricas` (ordenes, p_en_10, ndcg_en_10, guardar_etiqueta);
  - `paso7_clasificador`;
  - `paso8_servidor`, extendido con rutas por paso.
- **Nuevo:**
  - `fuentes/` (openalex con pyalex, doab, doaj, todos con el mismo registro);
  - `aprender.py` (Rocchio, MMR y el aviso de las rondas);
  - `conceptos.py` (nodos y nexos del grafo);
  - `llm.py` (una llamada, esquema JSON y respaldo sin LLM);
  - `sesiones.py` (JSON en `datos/sesiones/`);
  - `exportar.py` (md, bib y png);
  - `web/` (index.html por pasos, estilo.css, app.js y vis-network).
- **Presupuesto:** de 900 a 1,100 líneas, ya aceptado.
- **Saldo de OpenAlex:** si se agota (429), sale un aviso grande y nada se congela. La búsqueda amplia trae 100 documentos y no 300. Zeus sacará la clave gratuita.
- **Estudio a la par:** cada parte llega con su actualización del espacio LaTeX (Rocchio, MMR, LLM local, co-ocurrencia y bloques de código).

## Orden de construcción (cada parte funciona sola)
1. Pasos, modos, filtros e intenciones con OpenAlex (pyalex), historial y `NexuZ.bat`.
2. Enfoque con K-means y el mapa 2D, más tarjetas con Rocchio, Saltar y Deshacer, y el pozo para evaluar.
3. Grafo de conceptos, lista MMR y exportar.
4. LLM, con una llamada y su respaldo.
5. DOAB y DOAJ, después de verificar sus APIs y qué campos traen.

## Verificación
- Recorrido completo con la caché "agrivoltaic" sin red: modo Estudiante y modo Científico, con Ollama apagado (respaldo) y con Ollama prendido (los dos modelos).
- Página sin errores en la consola de Chrome.
- P@10 y nDCG@10 calculados con las tarjetas, y una prueba a mano de Rocchio y MMR con vectores pequeños.
- Aviso de saldo agotado probado con una respuesta 429 simulada en la prueba.

## Cómo retomar en una sesión nueva (léelo primero, sin el chat anterior)
- **Estado al 24 nov 2026:** las partes 1 a 5 tienen código e integración (`v3/flujo.py`, `servidor.py`, `sesion.py`, la web por pasos y las fuentes de pago apagadas sin clave). Son unas 1,024 líneas.
  - [probado] Sin red, con una sesión de 100 registros: enfoque sin LLM, 3 rondas de tarjetas, resultado con grafo y MMR, exportar .md/.bib, y las rutas del servidor.
  - Sin probar: los clics en el navegador, el LLM a través del servidor, y libros y otros temas en vivo (la caché vieja no sirve con las llaves nuevas).
  - Documentación lista para publicar (sin publicar): `README.md`, `docs/INSTALAR.md`, `docs/PUBLICAR_GITHUB.md`, `LICENSE` (MIT), `requirements.txt` y `.gitignore`.
- **Carpetas:**
  - `NexuZ/` tiene la v2, que funciona: `nexuz.py`, `evaluar.py`, `pasos/paso1..8` y `pasos/plantilla.html`, unas 700 líneas.
  - `NexuZ/respaldo_v1/` tiene la v1 completa con FastAPI. No se usa.
  - Las cachés de "agrivoltaic" y de `agrivoltaic AND "shading"` están en `NexuZ/datos/cache/`. Sirven para probar sin gastar saldo.
  - El espacio LaTeX está en `../espacio_nexuz/` y la hoja de ruta original en `../PLAN_Y_DECISIONES.md`.
- **Entorno:** `.venv` con Python 3.14 en `NexuZ/`. Falta instalar pyalex y ollama (`pip install pyalex ollama`). Gemma 3 4B se descarga solo con permiso de Zeus.
- **Reglas de Zeus:**
  - código mínimo, que estudia a unas 500 líneas por día y que debe ser creíble como suyo;
  - usar bibliotecas;
  - explicar el flujo en el chat antes de construir;
  - nada inventado ni simulado;
  - todo local;
  - las claves solo en `.env`;
  - marcas de origen [doc]/[probado]/[supuesto];
  - NexuZ filtra, no juzga.
- **Pendientes de Zeus:** sacar la clave gratuita de OpenAlex y elegir las 5 consultas de evaluación, que serán temas reales suyos.
- **Entrega:** documento PDF y presentación PDF, el 7 dic 2026 a las 16:00 (CDMX).

## Cambio del 19 nov 2026: varias fuentes a la vez (aprobado por Zeus)
Sustituye "una fuente por sesión" y quita "arrastrar varias fuentes a la vez" de lo descartado.
Siete agentes probaron fuentes el 19 nov [probado]. Entran, buscando en paralelo con `ThreadPoolExecutor`, quitando repetidos por DOI o título y marcando la fuente de cada documento:
- OpenAlex artículos (ya está) y OpenAlex libros (`type:book`).
- DOAJ (`doaj.org/api/search/articles/<consulta>`): sin clave, resumen 20/20, filtro de país MX.
- LA Referencia (`lareferencia.info/vufind/api/v1/search`, `filter[]=network_acronym_str:"MX"`): sin clave, con resumen.
- RU-UNAM (`ru.dgb.unam.mx/server/api/discover/search/objects`): sin clave, tesis; resumen solo 2/10, usar título si falta.
- Internet Archive: pendiente de decidir.
Descartadas: Semantic Scholar, CORE y Google Books (piden clave); Redalyc, Latindex, TESIUNAM, Revistas UNAM, DOAB, OAPEN y BASE (bloquean); arXiv y Europe PMC (fuera de tema); Colmex (muy chico).
Costo estimado: 80 a 100 líneas en `v3/fuentes.py`.

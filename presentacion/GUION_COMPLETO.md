# Guion completo (10 minutos)

Unión de `guion/cap0.md … cap6.md`. Los tiempos son acumulados desde 0:00; los de cada capítulo ya vienen en su archivo. Los tiempos y el ritmo (~2.3 palabras por segundo) son [supuesto] hasta ensayar con cronómetro.

| Capítulo (con tiempo acumulado) |
|---|
| Capítulo 0: Apertura (0:00–0:30) |
| Guion cap. 1: La necesidad (0:30–1:30) |
| Capítulo 2: La idea (1:30–2:30) |
| Guion cap. 3: Cómo piensa (2:30–5:00) |
| Guion hablado — Capítulo 4: Demostración (5:00–7:00) |
| Capítulo 5: ¿Funciona? (7:00–8:30) |
| Capítulo 6 · Límites y cierre (8:30–10:00) |


---

# Capítulo 0: Apertura (0:00–0:30)

Cifras reales [probado]: `evaluacion/pozos/geotermia.json` (`total_api` = 421) y `eolica.json` (233), consultas a OpenAlex.

## Diapositiva 1: cortinilla «nexuz --pregunta» (0:00–0:05)
«Hola, soy Zeus. Les cuento de dónde nace NexuZ.»

## Diapositiva 2: terminal y contador (0:05–0:20)
«Imagínate que te toca revisar la bibliografía de un tema. Buscas "geotermia" y la base de datos te contesta: cuatrocientos veintiún artículos. Cambias de tema, "eólica", y ahora son doscientos treinta y tres. Y esto es con una búsqueda muy acotada.»

## Diapositiva 3: «¿Y ahora qué leo?» (0:20–0:30)
«Y ahí viene la pregunta de siempre: ¿y ahora qué leo? Miles de resultados y ni idea por dónde empezar. NexuZ nace de esa pregunta.»

Tiempo total: ≈ 30 s (≈ 75 palabras habladas a ritmo tranquilo).

---

# Guion cap. 1: La necesidad (0:30–1:30)

Texto que dice Zeus, cronometrado. Fuente: `_compartido/motivacion.qmd`. Sin cifras inventadas.

## Cortinilla (0:30–0:35)
«Empiezo por contarles por qué hice esto.»

## Diapositiva «Mis revisiones crecían» (0:35–0:55)
«Cada vez que empezaba un proyecto, la revisión bibliográfica se hacía más larga. Me pasó en el cubículo de Alberto, en mi base de conocimiento y en el museo virtual. Escribía una pregunta en un buscador académico y me devolvía cientos de artículos, sin orden. No me faltaban artículos: me faltaba una forma de acercarme a ellos.»

## Diapositiva «Lo juntó con lo visto en clase» (0:55–1:15)
«En el curso de inteligencia artificial vimos TF-IDF, que convierte texto en números; K-means, que agrupa lo parecido; aprendizaje supervisado y un modelo de lenguaje que corre en mi computadora. Lo junté con mis proyectos de aprendizaje y automatización. Lo de clase dejó de ser ejercicio de cuaderno y se volvió una herramienta.»

## Diapositiva «Polaris recupera, falta filtrar» (1:15–1:30)
«Ya existen trabajos que recuperan artículos de varias bases, como Polaris, de Prado, Vanos y Rosales Chavez, 2026. Recuperar no es filtrar. NexuZ da el paso siguiente: filtra y acerca, no juzga.»

---

# Capítulo 2: La idea (1:30–2:30)

Lo que dice Zeus. Cronometrado a ritmo tranquilo (~2.3 palabras por segundo). Sirve también para el video del capítulo.

| Tiempo | Diapositiva | Lo que dice |
|---|---|---|
| 1:30 | Cortinilla «La idea» | «Vamos a la idea.» |
| 1:33 | Objetivo | «El objetivo es sencillo: convertir una pregunta vaga en un mapa de estudio y en una lista de lectura corta. Es justo lo que yo necesitaba en mis revisiones bibliográficas.» |
| 1:48 | Alcance | «El alcance es el flujo completo, desde la pregunta hasta exportar la lista, y lo evalúo con cinco temas reales. Y fíjate en lo que queda fuera: NexuZ no evalúa la calidad de ningún artículo.» |
| 2:03 | Finalidad | «La finalidad: que quien investiga vea los subtemas de sus resultados y decida hacia cuál acotar su búsqueda. La decisión sigue siendo de la persona.» |
| 2:15 | Filtra y acerca | «Por eso la idea cabe en una frase: NexuZ filtra y acerca, no juzga.» |
| 2:21 | El flujo | «Así se ve el recorrido, en seis pasos, de la pregunta a la exportación.» (Corre la animación; si no alcanza el tiempo, se avanza en el paso 5 y el video del capítulo la deja completa, ~27 s.) |

Total hablado: unos 105 s de voz más la animación; el capítulo cierra en 2:30. [supuesto: el ritmo de lectura se medirá al ensayar]

---

# Guion cap. 3: Cómo piensa (2:30–5:00)

Habla Zeus. Tiempos acumulados de la presentación. Marcas de origen en cada dato.

**2:30 · Cortinilla**
Ahora abrimos la caja. Sin magia: cuatro técnicas sencillas y una sola llamada a un modelo de lenguaje.

**2:35 · TF-IDF (≈35 s)**
Primero, cómo convierto texto en números. Cuento cuántas veces aparece cada palabra en un artículo; eso es TF. Luego la hago valer más si casi nadie más la usa; eso es IDF. Así «the» pesa casi nada y «earth-air» pesa mucho. [doc: fórmula suavizada de scikit-learn; probado: ejemplo con 4 títulos reales de geotermia]

**3:10 · K-means (≈30 s)**
Con esos números agrupo. K-means pone unos centros, cada artículo se une al más cercano, los centros se mueven y se repite hasta que nada cambia. Pruebo k de 3 a 6 y me quedo con el mejor según la silhouette. En la animación uso k = 3 solo para ilustrar; en la sesión real salió 6. [probado]

**3:40 · Silhouette honesta (≈20 s)**
Y aquí va lo honesto: en texto la silhouette sale baja. En una consulta de prueba salió cerca de 0.006, y la reporto tal cual. Los temas se traslapan, así que los grupos guían, no sentencian. [probado: resultados/agrivoltaic_silhouette.csv]

**4:00 · Rocchio (≈30 s)**
Cuando tú decides, NexuZ aprende. Tu búsqueda es una flecha: lo que te quedas la jala hacia allá y lo que tiras la empuja lejos. Esa es la fórmula de Rocchio, con alfa 1, beta 0.75 y gamma 0.15. [probado: v3/aprender.py]

**4:30 · MMR (≈20 s)**
Para la lista de lectura uso MMR: elijo lo más relevante y le bajo el puntaje a lo que se parece a lo ya elegido. Así la lista corta no repite. Los números de la animación son de juguete, y el letrero lo dice. [probado: λ = 0.7]

**4:50 · Una sola llamada al LLM (≈10 s)**
Y el modelo de lenguaje entra una sola vez, local con Ollama, solo para escribir la pregunta de enfoque. Si falla, hay un respaldo sin modelo y todo sigue. [probado: v3/llm.py]

**5:00 · Pasa al capítulo 4**
Sigamos: qué obtuvo NexuZ.

---

# Guion hablado — Capítulo 4: Demostración (5:00–7:00)

Lo que dice Zeus, cronometrado. También sirve como texto del video del capítulo. Si el internet falla, se usa `assets/demo.mp4` (grabación real de la misma app). No se dicen números de resultados: `[RESULTADOS PENDIENTES]`.

**5:00 · Cortinilla** (10 s)
Ahora sí, vamos a verlo funcionar.

**5:10 · Demo en vivo** (40 s)
Escribo una pregunta vaga: «intercambiador de calor tierra-aire». NexuZ busca en OpenAlex, que es un catálogo abierto de artículos, y trae unos cien. Limpia el texto, los agrupa por parecido y dibuja un mapa. Todo corre en mi computadora. Si la red falla, aquí está el video de respaldo; es la misma app.

**5:50 · Enfoque** (20 s)
Fíjate: NexuZ me propone tres temas y me pregunta cuál se acerca más a lo que busco. Yo elijo. La máquina no decide por mí.

**6:10 · Tarjetas a ciegas** (20 s)
Después vienen las tarjetas. En la primera ronda decido sin saber quién trajo cada documento: «me lo quedo» o «basura». Con esas respuestas, las siguientes rondas se acercan a lo que me interesa.

**6:30 · Mapa y lista** (15 s)
Al final tengo un mapa de conceptos y una lista de lectura corta, con la razón de cada artículo. Y la puedo exportar. Recuerda: NexuZ filtra y acerca, no juzga.

**6:45 · Calificar a ciegas** (15 s)
Para evaluar sin trampa, un experto califica a ciegas, sin saber qué sistema trajo cada artículo. Una sola pregunta: «¿te serviría para estudiar este tema?». Con eso medimos, y de eso hablo en el siguiente capítulo.

**7:00 · Fin del capítulo**

---

# Capítulo 5: ¿Funciona? (7:00–8:30) — guion hablado de Zeus

Duración total: 1 min 30 s. Diapositivas en `presentacion/capitulos/cap5.html`.

**[7:00 · cortinilla «nexuz --evaluar» · 5 s]**
Ahora la pregunta importante: ¿esto de verdad ayuda?

**[7:05 · Cinco temas, cinco expertos · 15 s]**
Probé NexuZ con cinco temas reales: geotermia con intercambiadores tierra-aire, energía eólica en México, disconfort térmico en oficinas, modelos de lenguaje para revisiones sistemáticas y secado solar de pigmentos. Cada tema lo calificó un experto distinto.

**[7:20 · Un pozo, a ciegas · 20 s]**
Para que no haya trampa, junté los diez primeros resultados de tres sistemas: búsqueda por palabras clave, el orden de OpenAlex y NexuZ. Los revolví en un solo pozo. El experto califica cada artículo sin saber quién lo trajo.

**[7:40 · Dos métricas · 20 s]**
Medimos con dos números. P@10 pregunta: de los diez primeros, ¿cuántos le sirven al experto? Y nDCG@10 pregunta lo mismo, pero además premia que los buenos estén arriba y no al fondo de la lista.

**[8:00 · Conteos contra la web · 15 s]**
También revisé que la API cuente igual que la página web de OpenAlex para la misma consulta, tal como hizo Polaris.

**[8:15 · Resultados · 15 s]**
Y entonces, ¿qué salió? [Leer los números reales de la tabla cuando existan: PENDIENTE, no inventar ninguno.]

---

# Capítulo 6 · Límites y cierre (8:30–10:00)

**[8:30–8:35] Cortinilla** (`$ nexuz --capitulo 6`)
> Antes de terminar, déjame decirte lo que NexuZ todavía no hace.

**[8:35–9:05] Límites honestos**
> Fíjate que no todo está resuelto. Evalué solo cinco temas, y un solo experto calificó cada uno: es una muestra pequeña.
> La silhouette, que es la medida de qué tan separados quedan los grupos, sale baja con texto; los grupos son una guía, no una verdad.
> Además dependo de OpenAlex y de que los artículos traigan resumen. Y la demo que viste usa sesiones precalculadas.

**[9:05–9:35] Código abierto y QR**
> Todo es abierto: el código con licencia GPL-3.0 y los contenidos con CC BY-SA 4.0.
> En el repositorio están los libros del curso «NexuZ desde cero», la demo y el código. Escanea el QR, o busca github.com/zeus0-3/nexuz.

**[9:35–10:00] Cierre** (`$ nexuz --gracias`)
> NexuZ filtra y acerca, no juzga. Gracias.
> (Quédate en la pantalla para preguntas.)

Nota: el QR es un marcador hasta instalar `qrcode` (`pip install qrcode[pil]`) y generar `assets/qr_nexuz.png`.

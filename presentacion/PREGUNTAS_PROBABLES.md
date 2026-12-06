# Chuleta de preguntas probables para la defensa de NexuZ

Respuestas cortas para decir en voz alta (2–4 frases). Entre corchetes va el respaldo: `archivo:línea` del código
congelado o el dato verificable. Marcas: [doc] documentación oficial, [probado] salida real que ya existe en el repo,
[supuesto] cosa que no se ha medido. Donde falta un número de la evaluación dice `[RESULTADOS PENDIENTES]`: no lo inventes,
léelo de `resultados/evaluacion/` cuando existan.

Frase central, por si te pierdes: **«NexuZ filtra y acerca, no juzga.»**

---

## A. La idea y el alcance

**1. ¿Qué hace NexuZ en una frase?**
Convierte una pregunta vaga en un mapa de estudio y una lista de lectura corta, sobre unos 100 artículos que trae de OpenAlex. No dice qué artículo es bueno: acerca lo que se parece a lo que buscas y lo separa en temas. [`v3/sesion.py:15` (n=100), `GUIA_PARA_CLAUDE.md`]

**2. ¿En qué se diferencia de Polaris?**
Polaris (Prado, Vanos y Rosales Chavez, 2026) recupera de varias bases y exporta en RIS; según su resumen no describe filtrar ni priorizar. NexuZ ataca el paso siguiente: agrupar, acercar y ordenar lo ya recuperado. De Polaris tomamos ideas (bitácora de búsquedas, RIS, validar conteos API contra web), no su código. [`NOTICE.md`; `v3/fuentes/__init__.py:19` bitácora; `v3/exportar.py:54` RIS; [@prado2026], DOI 10.1016/j.softx.2026.103024]

**3. ¿Y frente a Google Scholar?**
Scholar es un buscador general y su orden es opaco: no se sabe por qué un artículo aparece primero. En NexuZ cada tarjeta puede mostrar las palabras que la acercan a la consulta y todo el cálculo se puede revisar en el código. Además corre en tu computadora y exporta .md, .bib y .ris. [`v3/flujo.py:126-128` por_que; `pasos/paso4_explicar.py`] No comparamos contra Scholar en la evaluación [supuesto: no se midió].

**4. ¿Por qué dices que no juzga la calidad de los artículos?**
Porque lo que mide es parecido de texto (título y resumen), no rigor, citas ni revisión por pares. «Relevante» lo decide la persona que califica. Hasta el prompt al LLM dice «No juzgues la calidad de los artículos». [`v3/llm.py:46`]

**5. ¿Para quién es?**
Para quien arranca una revisión bibliográfica y tiene miles de resultados sin saber qué leer primero. Nació de las revisiones de Zeus (cubículo de Alberto, base de conocimiento, museo virtual).

---

## B. Cómo piensa (técnica)

**6. ¿Por qué TF-IDF y no embeddings?**
Porque TF-IDF es lo visto en el curso, corre en segundos sin GPU y es explicable: se puede decir qué palabras pesan. Con embeddings se capta mejor el sentido, pero se pierde esa transparencia y hay que descargar un modelo. No comparamos ambos [supuesto: no se midió]; queda como trabajo futuro. [`pasos/paso2_limpiar.py:48-51`; `@salton1988`]

**7. ¿Cómo prepara el texto TF-IDF?**
Usa título más resumen, quita etiquetas, LaTeX y la nota de derechos, y quita stopwords en inglés y español más palabras de dominio («study», «results»…). Toma palabras sueltas y pares, que aparezcan en al menos 2 artículos, con `sublinear_tf`. [`pasos/paso2_limpiar.py:30-33, 48-51`]

**8. ¿Por qué K-means y cómo se elige k?**
K-means es simple, conocido del curso y da grupos con un centro que se puede nombrar. Se prueba k de 3 a 6 y se queda el de mayor silhouette (coseno), sin aceptar grupos de menos de 5 artículos. Semilla fija 42 para que repita. [`pasos/paso3_agrupar.py:28-40`; `@macqueen1967`, `@rousseeuw1987`]

**9. ¿Qué significa una silhouette baja? La tuya sale casi en cero.**
Que los grupos no están claramente separados: los temas se mezclan, algo normal en texto científico de un mismo campo. En la consulta «agrivoltaic» salió entre 0.003 y 0.006 según k (ganó k=3 con 0.0059) [probado: `resultados/agrivoltaic_silhouette.csv`]; el 0.0096 del episodio 6 es de otra consulta (geotermia). Por eso NexuZ no presenta los grupos como verdad: son «temas posibles» para que elijas enfoque. Lo decimos con honestidad en las limitaciones.

**10. ¿Por qué quitan las palabras de la consulta antes de agrupar?**
Porque casi todos los artículos las tienen y no ayudan a separarlos: ponerlas en cero hace que los grupos se distingan por lo demás. [`pasos/paso3_agrupar.py:20-25`]

**11. ¿Qué es Rocchio y qué parámetros usa de verdad?**
Es el método clásico de realimentación: la nueva consulta es la anterior más el promedio de lo que dejaste menos el promedio de lo que tiraste. En el código α=1, β=0.75, γ=0.15, y se recortan los negativos a cero. [`v3/aprender.py:13-16`; `@rocchio1971`] Antes de Rocchio la consulta ya suma 0.5 × el centro del grupo elegido y 0.3 × las «pistas» de la intención. [`v3/flujo.py:65-67`]

**12. ¿Qué es MMR y qué valor de λ usan?**
MMR elige la lista de lectura equilibrando «parecido a la consulta» y «distinto de lo ya elegido» para no repetir. Con λ=0.7: 70 % parecido, 30 % novedad (coseno entre documentos). Entre más alto λ, más relevancia y menos diversidad. [`v3/aprender.py:19-30`; `@carbonell1998`]

**13. ¿Cómo se arma el grafo de conceptos?**
Los nodos son los términos TF-IDF que aparecen en más de los artículos que dejaste (hasta 40, los más frecuentes); un nexo une dos términos si comparten al menos 2 documentos y cada uno se une solo a sus 3 compañeros más fuertes. [`v3/conceptos.py:1-28`]

**14. ¿Por qué solo 3 rondas de tarjetas y qué ve la ronda 1?**
Tres rondas es un tope práctico para no cansar a la persona (se puede terminar antes). La ronda 1 es a ciegas: sin «por qué», para que la calificación no dependa de la explicación del sistema. [`v3/flujo.py:16, 24-28, 103`]

---

## C. El LLM

**15. ¿Por qué una sola llamada al LLM?**
Porque el LLM se usa solo para redactar la pregunta de enfoque y una consulta acotada por grupo; el resto lo hace matemática reproducible. Una llamada es más barata, más rápida (el modelo grande tarda más de 2 minutos con 6 grupos) y deja menos lugar a que el modelo invente [supuesto]. [`v3/llm.py:1, 5-7, 38-46`]

**16. ¿Qué pasa si no hay LLM, Ollama está apagado o el modelo no está instalado?**
La app sigue: usa un respaldo fijo con una opción por grupo y su etiqueta, y la pregunta «¿Cuál de estos temas se acerca más a lo que buscas?». Esto cubre modelo no instalado, Ollama apagado, tiempo agotado (180 s) y JSON roto o con número de opciones distinto al de grupos. [`v3/llm.py:24-35, 47-62`] El usuario también puede elegir «seguir sin LLM». [`v3/flujo.py:53-57`]

**17. ¿Y si se acaba el saldo de OpenAlex (error 429)?**
Se lanza `SinSaldo`, no se reintenta, se anota en la bitácora `datos/registro.csv` y el servidor responde con un aviso grande en la página en vez de congelarse. Lo ya buscado sigue disponible en la caché. [`v3/fuentes/__init__.py:15, 37-39`; `v3/servidor.py:24-25`] La prueba con un 429 simulado está en el plan [`PLAN_FINAL.md`, Verificación]; confirma que ya se corrió antes de decir «probado».

**18. ¿Cuál LLM usan y quién ve mis datos?**
Ollama local: `gemma3:4b` (rápido) o `qwen3.5:9b` (cuidadoso, el predeterminado). Al LLM solo se le mandan etiquetas de grupos y tres títulos por grupo, y todo corre en la máquina. [`v3/llm.py:6, 41-43`]

---

## D. Evaluación

**19. ¿Cómo evitan sesgar la evaluación?**
Con un pozo ciego: se juntan los 10 primeros de los tres sistemas (palabras clave, orden de OpenAlex y NexuZ), se quitan repetidos y se revuelven con semilla 42. El evaluador califica Sí/No sin saber qué sistema trajo cada artículo, y la página que recibe ni siquiera lleva los órdenes. [`v3/flujo.py:89-92`; `pasos/paso6_metricas.py:24-37`; `evaluacion/pozos.py:33` (`"ordenes": None`)]

**20. ¿Cuáles son los tres sistemas que comparan?**
Palabras clave: cuántas palabras de la consulta tiene el artículo (como Ctrl+F). OpenAlex: su orden original. NexuZ: similitud TF-IDF con la consulta. [`pasos/paso6_metricas.py:14-21`] Ojo: en la evaluación se usa la pregunta tal cual (`general=True`), así que mide la **ronda 1**, sin Rocchio ni MMR ni elección de grupo. [`v3/flujo.py:76-77`, `evaluacion/pozos.py:25`]

**21. ¿Por qué P@10 y nDCG@10?**
Porque quien consulta suele mirar solo los primeros resultados. P@10 es la fracción de relevantes en los primeros 10; nDCG@10 además premia que un relevante esté en el lugar 1 y no en el 10. [`pasos/paso6_metricas.py:51-63`; `@jarvelin2002`]

**22. ¿Cuáles son los resultados?**
`[RESULTADOS PENDIENTES]`. Se generan con `python -m evaluacion.metricas` en `resultados/evaluacion/` (metricas_por_tema.csv, metricas_promedio.csv, metricas.png). No cites números que no salgan de ahí.

**23. ¿Qué pasa con los artículos que nadie calificó?**
Como los tres sistemas se juzgan sobre el mismo pozo (la unión de sus tops 10), todo lo que entra al top 10 de alguno está calificado. Lo que quede sin etiquetar cuenta como 0. [`pasos/paso6_metricas.py:51-53`] El nDCG@10 se calcula contra las etiquetas del pozo, no contra los 100 documentos completos.

**24. ¿Qué limitaciones tiene la evaluación?**
Cinco temas, un solo evaluador por tema (no hay acuerdo entre jueces), sin prueba de significancia estadística, y los temas son los de gente cercana a Zeus. Con 5 temas no se puede generalizar; es una evidencia inicial. [`evaluacion/temas.json`; `PLAN_FINAL.md`]

**25. ¿Por qué un solo evaluador por tema?**
Porque se necesita a un experto real en cada tema (geotermia, eólica, disconfort, LLM, secado solar) y para esta entrega hubo uno por tema. Por eso no se afirma significancia: con más tiempo, dos jueces por tema y kappa de Cohen.

**26. El orden «OpenAlex» es el de relevancia de su propio buscador. ¿No es injusto?**
Es la línea base natural de quien busca ahí. Con `search` OpenAlex ordena por relevancia por defecto [doc, por verificar]. El registro de cada artículo guarda su `posicion_openalex`. [`pasos/paso1_buscar.py:42`] Si ya se aplicó un sort distinto (intención «ya lo hizo»: más citados), la línea base cambia; la evaluación no lo usa. [`v3/sesion.py:10`]

**27. ¿Qué es el clasificador de paso 7 y qué aporta?**
Una regresión logística sobre el texto con las etiquetas del evaluador; sirve para ver qué palabras empujan a «relevante» y a «no relevante». Solo corre si hay al menos 10 etiquetas y 3 de cada clase. Es exploratorio, no se usa para ordenar. [`pasos/paso7_clasificador.py:27`; `evaluacion/metricas.py:67-70`]

**28. ¿Validaron los conteos de la API contra la web, como Polaris?**
El script guarda `total_api` por tema; `total_web` se llena a mano en openalex.org. `[RESULTADOS PENDIENTES]` hasta que se capture. [`evaluacion/pozos.py:16-19`; `evaluacion/metricas.py:56-57, 64`]

---

## E. Limitaciones, licencias y privacidad

**29. ¿Cuáles son las limitaciones del sistema?**
Solo ve título y resumen (artículos sin resumen se excluyen con `has_abstract:true`); depende de que OpenAlex traiga bien los datos; solo trabaja con unos 100 artículos por búsqueda; los grupos son poco nítidos (silhouette baja); TF-IDF no capta sinónimos; y la consulta debe ir en inglés para mejores resultados. [`v3/fuentes/openalex.py:12`; `v3/sesion.py:15`; `pasos/paso3_agrupar.py:28`; `v3/flujo.py:44` mensaje «Prueba en inglés»]

**30. ¿Qué licencias tiene?**
Código bajo GPL-3.0; libros, informe, guiones, videos y figuras bajo CC BY-SA 4.0. Los metadatos de OpenAlex son CC0; vis-network es Apache-2.0/MIT. Las fuentes de pago son opcionales y exigen la clave propia del usuario. [`NOTICE.md`; `.env.example`; `docs/FUENTES_DE_PAGO.md`]

**31. ¿Qué pasa con la privacidad?**
Todo corre local: el servidor escucha solo en 127.0.0.1 y las sesiones, la caché y las etiquetas se guardan en `datos/`. Lo único que sale a internet son las consultas a las APIs (OpenAlex, y las fuentes que el usuario encienda). Las claves viven en `.env`, que está en `.gitignore`. [`v3/servidor.py:38`; `.gitignore`; `.env.example`] Unpaywall solo se usa si el usuario pone su correo en `.env`.

**32. ¿Reproducibilidad?**
Semilla 42 en K-means, el mapa 2D (`TruncatedSVD`) y el revuelto del pozo; y caché de las búsquedas, así que la misma consulta da los mismos 100 artículos mientras no se borre la caché. [`pasos/paso3_agrupar.py:32, 59`; `v3/flujo.py:91`; `pasos/paso1_buscar.py:47-51`] El LLM no es determinista; por eso los pozos de evaluación usan `sin_llm`. [`evaluacion/pozos.py:24`]

---

## F. Cierre

**33. ¿Qué haría con más tiempo?**
Más temas y dos evaluadores por tema con acuerdo entre jueces; prueba de significancia; comparar TF-IDF contra embeddings; evaluar también Rocchio y MMR (hoy se mide solo la ronda 1); más idiomas en la consulta; y probar con revisiones reales en curso. [supuesto: son planes, no resultados]

**34. ¿Qué fue lo más difícil o lo que no salió?**
Decirlo con franqueza: que los grupos de K-means salen poco separados (silhouette cercana a 0) [probado] y que el modelo grande de LLM tarda mucho. Se resolvió con respaldo sin LLM y presentando los grupos como sugerencias.

**35. ¿Qué aprendiste del curso que se ve aquí?**
TF-IDF, K-means y silhouette, aprendizaje supervisado (clasificador de relevancia), LLM local con salida estructurada, y evaluación con métricas de recuperación de información.

---

## Datos a la mano

| Dato | Valor | Dónde |
|---|---|---|
| Artículos por búsqueda | 100 | `v3/sesion.py:15` |
| k de K-means | 3 a 6, grupo mínimo 5, semilla 42 | `pasos/paso3_agrupar.py:28-32` |
| Rocchio | α=1, β=0.75, γ=0.15 | `v3/aprender.py:13` |
| MMR | λ=0.7 | `v3/aprender.py:19` |
| Rondas máximas | 3; la ronda 1 muestra la unión sin repetir de los 10 primeros de tres órdenes (hasta 30 tarjetas); las rondas 2 y 3 traen 10 tarjetas nuevas cada una | `v3/flujo.py:16, 107` |
| Tiempo máximo del LLM | 180 s, una sola llamada | `v3/llm.py:7` |
| Modelos | gemma3:4b / qwen3.5:9b | `v3/llm.py:6` |
| Silhouette «agrivoltaic» | 0.0059 (k=3), 0.0042 (k=4), 0.0031 (k=5), 0.0032 (k=6); gana k=3 (grupo más chico = 20) por la regla de `elegir_k`. El 0.0096 con k=6 del episodio 6 es de otra consulta, la de geotermia [probado: `produccion/tutorial/ep06`] | `resultados/agrivoltaic_silhouette.csv` |
| Temas de evaluación | 5 (geotermia, eólica, disconfort, IA, pigmentos) | `evaluacion/temas.json` |
| Métricas finales | `[RESULTADOS PENDIENTES]` | `resultados/evaluacion/` |

Código GPL-3.0 · contenidos CC BY-SA 4.0 · © 2026 Zeus Neory López Flores.

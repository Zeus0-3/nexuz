# Guion cap. 3: Cómo piensa (2:30–5:00)

Habla Zeus. Tiempos acumulados de la presentación. Marcas de origen en cada dato.

**2:30 · Cortinilla**
Ahora abrimos la caja. Sin magia: cuatro técnicas sencillas y una sola llamada a un modelo de lenguaje.

**2:35 · TF-IDF (≈35 s)**
Primero, cómo convierto texto en números. Cuento cuántas veces aparece cada palabra en un artículo; eso es TF. Luego la hago valer más si casi nadie más la usa; eso es IDF. Así «the» pesa casi nada y «earth-air» pesa mucho. [doc: fórmula suavizada de scikit-learn; probado: ejemplo con 4 títulos reales de geotermia]

**3:10 · K-means (≈30 s)**
Con esos números agrupo. K-means pone unos centros, cada artículo se une al más cercano, los centros se mueven y se repite hasta que nada cambia. Pruebo k de 3 a 6 y me quedo con el mejor según la silhouette. En la animación uso k = 3 solo para ilustrar; en la sesión real salió 6. [probado]

**3:40 · Silhouette honesta (≈20 s)**
Y aquí va lo honesto: en texto la silhouette sale baja. En una consulta de prueba («agrivoltaic») salió cerca de 0.006, y la reporto tal cual. Los temas se traslapan, así que los grupos guían, no sentencian. [probado: resultados/agrivoltaic_silhouette.csv]

**4:00 · Rocchio (≈30 s)**
Cuando tú decides, NexuZ aprende. Tu búsqueda es una flecha: lo que te quedas la jala hacia allá y lo que tiras la empuja lejos. Esa es la fórmula de Rocchio, con alfa 1, beta 0.75 y gamma 0.15. [probado: v3/aprender.py]

**4:30 · MMR (≈20 s)**
Para la lista de lectura uso MMR: elijo lo más relevante y le bajo el puntaje a lo que se parece a lo ya elegido. Así la lista corta no repite. Los números de la animación son de juguete, y el letrero lo dice. [probado: λ = 0.7]

**4:50 · Una sola llamada al LLM (≈10 s)**
Y el modelo de lenguaje entra una sola vez, local con Ollama, solo para escribir la pregunta de enfoque. Si falla, hay un respaldo sin modelo y todo sigue. [probado: v3/llm.py]

**5:00 · Pasa al capítulo 4**
Sigamos: qué obtuvo NexuZ.

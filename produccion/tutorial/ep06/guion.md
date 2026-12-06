# Guion del episodio 06: Agrupar con K-means, silhouette y mapa 2D

Duración estimada: 10 a 12 minutos a ritmo tranquilo. Voz cálida, primera persona. Las marcas [PANTALLA: …] son para la edición.

## 1. Apertura

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 06 --kmeans»]

Hola, bienvenida, bienvenido otra vez. Soy Zeus y este es el episodio seis de «NexuZ desde cero».

En el episodio anterior limpiamos los textos de los artículos y los convertimos en una matriz de números con TF-IDF. Cada artículo quedó como un renglón de casi dos mil números. Una matriz es solo una tabla de números, como una hoja de cálculo: cada renglón es un artículo y cada columna es una palabra. Hoy vamos a hacer algo muy bonito con esa tabla: vamos a descubrir qué temas se esconden dentro de los cien artículos que trajo la búsqueda.

[PANTALLA: diagrama del flujo de NexuZ con el paso 3 resaltado]

Haremos tres cosas. Primero, agrupar los artículos con K-means. Después, elegir cuántos grupos usar con una calificación que se llama silhouette. Y al final, dibujarlos en un mapa de dos dimensiones. No necesitas saber programar. Iremos despacio y te voy a explicar cada palabra nueva la primera vez que aparezca.

## 2. ¿Qué es agrupar con K-means?

[PANTALLA: animación de cien fotos cayendo al suelo y juntándose en montoncitos]

Empecemos con una imagen. Imagina que vacías en el suelo una caja con cien fotos de un viaje, sin etiquetas. Las empiezas a separar en montoncitos: las de playa, las de comida, las de la familia, las de las calles. Nadie te dijo cuáles eran los montoncitos. Los descubriste porque unas fotos se parecen más entre sí que con las otras.

A eso se le llama agrupar, o clustering en inglés: juntar cosas parecidas sin que nadie te diga de antemano los grupos.

[PANTALLA: animación de K-means, puntos y tres centros que se mueven]

K-means hace algo parecido, pero con números. Funciona así. Primero, tú eliges la letra k, que es cuántos montoncitos quieres. Segundo, el método pone k centros iniciales. La biblioteca, que es una caja de herramientas de Python ya hechas, los escoge al azar, con un truco para que queden separados. Un centro es como el artículo promedio de un grupo, el punto de reunión de ese montoncito. Tercero, cada artículo se va con el centro que le queda más cerca; cerca quiere decir que se parecen más sus palabras. Cuarto, cada centro se mueve al promedio de los artículos que juntó. Y repite el tercer y cuarto paso hasta que ya nada cambia.

Fíjate que K-means tiene un problema: tú tienes que decirle cuántos grupos. ¿Y cómo sabes cuántos? Para eso existe la silhouette.

[PANTALLA: dibujo de un punto con la flecha a su grupo y la flecha al grupo vecino]

La silhouette, que en español sería «silueta», califica qué tan bien quedó cada artículo, como la nota de un examen. Compara dos distancias: qué tan cerca está de su propio grupo y qué tan cerca está del grupo vecino. Si está mucho más cerca del suyo, la calificación se acerca a uno; es como alguien que se siente en su lugar en una fiesta. Si da igual, se acerca a cero. Y si estaría mejor en el otro grupo, sale negativa. Se promedia para todos los artículos, y así cada k tiene su calificación. Probamos varios k y nos quedamos con el mejor.

[PANTALLA: sombra de un objeto en la pared]

Y una última idea: el mapa en dos dimensiones. Nuestra matriz tiene 1945 columnas, y cada columna es una dimensión, una forma distinta de medir a los artículos. Una pantalla solo tiene dos. Entonces buscamos las dos direcciones en las que los artículos más se diferencian y los dibujamos ahí. Es como la sombra de un objeto en la pared: ves la forma general, pero pierdes información.

## 3. ¿Para qué lo usamos en NexuZ?

[PANTALLA: flujo de NexuZ, paso 3 iluminado, con tres flechas de salida]

Este es el paso tres del flujo. Ya buscamos en OpenAlex, que es un catálogo abierto de artículos científicos. Ya limpiamos el texto, y ahora agrupamos. Lo que sale de aquí se usa en tres lugares. Uno: las etiquetas de cada grupo, que son cinco palabras que lo describen. Dos: la pregunta de enfoque, donde una sola llamada al LLM local, un modelo de lenguaje que corre en tu propia computadora, lee los grupos y te pregunta qué te interesa más. Y tres: los puntos del mapa, cada uno del color de su grupo.

Hay un detalle importante. Antes de agrupar, quitamos las palabras de la consulta; la consulta es el texto que escribiste para buscar. Si buscaste «earth-air heat exchanger», casi todos los artículos dicen earth, air y heat. En la búsqueda de geotermia, «earth» aparece en 99 de los 100 artículos. Piénsalo así: separar a los asistentes de una fiesta por «fue a la fiesta» no sirve, porque todos fueron. Una palabra que está en todos no sirve para separar a unos de otros, así que la apagamos.

Y recuerda la idea central de NexuZ: filtra y acerca, no juzga. Los grupos son una ayuda para orientarte, no dicen qué artículo es bueno o malo.

## 4. El código, línea por línea

[PANTALLA: VS Code con pasos/paso3_agrupar.py; recorrido de código línea por línea con el motor de video]

Ahora sí, el código. Es el archivo paso3_agrupar.py. Tiene cinco funciones cortas. Una función es una receta con nombre: la escribes una vez y la usas cuando la necesites, dándole ingredientes y recibiendo un resultado. Si algo se ve raro, no te preocupes: vamos línea por línea.

[PANTALLA: líneas 1 a 6 resaltadas]

Arriba están las importaciones, que son traer herramientas ya hechas. Traemos numpy, que hace cuentas con bloques de números. Traemos KMeans, que forma los grupos. TruncatedSVD, que reduce las columnas para el mapa. silhouette_score, que da la calificación. Y normalize, que deja cada renglón midiendo uno.

[PANTALLA: líneas 9 a 17 resaltadas]

La primera función es terminos_consulta. Su trabajo es encontrar qué columnas de la matriz corresponden a lo que preguntaste. Empieza con una lista vacía, una cajita. Luego recorre cada palabra de la consulta, ya cortada con la misma limpieza que usamos para los artículos, así que palabras como «to» y «or» desaparecen. Para cada palabra prueba variantes, con «s», con «es», sin «s», porque OpenAlex a veces escribe «exchangers» aunque tú escribiste «exchanger». Si la variante existe en el vocabulario y no está ya guardada, la agrega. Al final devuelve la lista. En la geotermia salen diez términos: cinco palabras y cinco pares de palabras.

[PANTALLA: líneas 20 a 25 resaltadas]

La segunda función es sin_consulta. Crea una máscara, que es una plantilla de unos con tantos elementos como columnas. Un uno dice «déjala pasar». En las posiciones de la consulta pone ceros, que dicen «apágala». Luego multiplica la matriz por la máscara y vuelve a normalizar para que cada artículo mida uno otra vez. Verás en la salida que el peso de «earth» baja de cero punto cero cuarenta y siete a cero.

[PANTALLA: líneas 28 a 40 resaltadas]

La tercera es elegir_k, la más importante. Recibe la matriz y tres opciones con valor por defecto: probar de tres a seis grupos y no aceptar grupos de menos de cinco artículos. Crea una lista y un diccionario vacíos; el diccionario es una cajita que guarda pares, como una palabra y su significado. Luego repite para k igual a tres, cuatro, cinco y seis. En cada vuelta crea un KMeans y lo entrena, que quiere decir que lo deja acomodar los centros con nuestros datos. Fíjate en dos detalles: n_init igual a diez significa que lo corre diez veces con centros iniciales distintos y se queda con el mejor; y random_state igual a cuarenta y dos fija el azar para que a ti te salga lo mismo que a mí.

Después anota la silhouette, la inercia, que mide qué tan apretados quedaron los grupos, y el tamaño del grupo más chico. Filtra los k que tengan grupos muy pequeños, escoge el de mayor silhouette y devuelve ese modelo con la tabla completa.

[PANTALLA: líneas 43 a 53 resaltadas]

La cuarta es nombrar_grupos. Calcula el peso promedio de cada término en todos los artículos. Luego, para cada centro, resta ese promedio al centro y ordena: así quedan primero las palabras en las que el grupo supera al promedio. De esas, descarta las que pertenezcan a la consulta y se queda con cinco. Esas cinco palabras son el nombre del grupo.

[PANTALLA: líneas 56 a 59 resaltadas]

Y la quinta es mapa_2d. Una sola línea de trabajo: TruncatedSVD con dos componentes. Es como el PCA que vimos en clase, otra técnica para reducir dimensiones, pero acepta matrices con muchos ceros. Y ojo: al pasar a dos dimensiones se pierde información, el mapa es una aproximación.

## 5. Pruébalo tú

[PANTALLA: terminal; se escribe `.venv\Scripts\python.exe produccion\tutorial\ep06\demo.py` y aparece la salida]

Vamos a correrlo. En la terminal, dentro de la carpeta de NexuZ, escribimos el comando que ves en pantalla. Usa la caché de geotermia, así que no necesita internet.

[PANTALLA: salida, sección 3 resaltada]

Mira la tabla. Probó k de tres a seis. Las silhouettes son todas bajitas, menores a cero punto cero uno. Te lo digo con honestidad: eso suele indicar que los grupos se traslapan, es decir, que unos grupos se encuentran encimados sobre otros. Es de esperarse: los cien artículos hablan más o menos del mismo tema y las fronteras son borrosas. Por eso los grupos son una guía para orientarse y no una verdad absoluta. No te preocupes por el número: con otros temas puede salir distinto. Ganó k igual a seis, con cero punto cero cero nueve seis, y el grupo más chico tiene seis artículos, así que pasó el filtro.

[PANTALLA: salida, sección 4 resaltada]

Y aquí están los seis grupos con sus palabras. Uno habla de tubería, velocidad, entrada y salida: pipe, velocity, inlet, outlet. Otro, de chimenea solar. Fíjate que las palabras de la consulta ya no aparecen. Eso era lo que queríamos.

## 6. Resumen y ejercicio

[PANTALLA: viñetas del resumen, una por una]

Resumamos. Agrupar es juntar artículos parecidos sin etiquetas previas. K-means lo hace con k centros que se van acomodando. La silhouette califica qué tan separados quedan los grupos y nos ayuda a elegir k. Antes de agrupar apagamos las palabras de la consulta. Cada grupo se nombra con las cinco palabras en que más supera al promedio. Y el mapa de dos dimensiones nos da las coordenadas para dibujar, a costa de perder algo de información.

[PANTALLA: texto del ejercicio]

Tu ejercicio es sencillo. Abre el demo y, donde llama a elegir_k, escribe k_min igual a dos y k_max igual a ocho. Corre otra vez y anota qué k gana y cuál es su silhouette. Si te atoras, la pista está en el libro.

[PANTALLA: logo de NexuZ y texto «Siguiente: episodio 07»]

Gracias por acompañarme. Nos vemos en el siguiente episodio.

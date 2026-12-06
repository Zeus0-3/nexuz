# Guion del episodio 05: Limpiar texto y TF-IDF

Duración estimada: 10 a 12 minutos (unas 1 500 palabras a ritmo tranquilo). Voz cálida, en primera persona.

## 0. Cortinilla (0:00)

[PANTALLA: cortinilla de terminal con el texto `$ nexuz episodio 05 --tfidf`]

Hola, qué gusto que estés aquí. Soy Zeus y este es el episodio cinco de «NexuZ desde cero».

## 1. Bienvenida (0:15)

[PANTALLA: repaso rápido del episodio 04, la caché con los cien artículos]

En el episodio anterior aprendimos a traer artículos de OpenAlex, un catálogo gratuito de artículos científicos. Y los guardamos en una caché, que es una copia en tu computadora, para no gastar saldo dos veces. Ahora tenemos cien resúmenes ahí. Pero fíjate: siguen siendo texto. Y una computadora no entiende texto, entiende números.

Hoy vamos a dar ese paso. Vamos a limpiar el texto y a convertirlo en una tabla de números. Si nunca has programado, no te preocupes: lo vamos a hacer juntos, línea por línea, y cada palabra rara la explico la primera vez que sale.

## 2. ¿Qué es scikit-learn, y qué es TF-IDF? (1:15)

[PANTALLA: ilustración de una cocina equipada con la licuadora etiquetada «scikit-learn»]

Empecemos por scikit-learn. Es una biblioteca de Python. Python es el lenguaje con el que le damos instrucciones a la computadora. Y una biblioteca es un conjunto de herramientas que otra gente ya construyó y que tú puedes usar sin escribirlas desde cero. Piensa en una cocina equipada: no fabricas la licuadora, solo la enciendes.

scikit-learn trae herramientas para encontrar patrones en datos. Hoy usamos una de ellas, el TfidfVectorizer. Es un nombre largo, pero no te asustes: es solo la máquina que va a hacer las cuentas.

[PANTALLA: una oración dividida en palabras sueltas, cada una en su cuadrito: «earth», «air», «heat», «exchanger»]

Necesitamos tres ideas. La primera es el token: un pedacito de texto que contamos, casi siempre una palabra. La segunda son las stopwords, o palabras vacías: «the», «de», «que». Salen en todos lados y no dicen de qué trata un texto, así que las ignoramos.

[PANTALLA: dos rótulos grandes, «TF» e «IDF», aparecen uno a uno]

La tercera idea es TF-IDF, y en realidad son dos ideas multiplicadas.

La primera es TF, que significa frecuencia del término: cuántas veces sale una palabra en un artículo. Si «exchanger» sale muchas veces en un artículo, seguramente de eso habla.

La segunda es IDF, que significa frecuencia inversa en documentos: qué tan rara es esa palabra en todos los artículos juntos. Si una palabra sale en los cien artículos, no distingue a ninguno. Si sale en tres, sí.

Al multiplicarlas sale un número, que llamamos el peso. Es alto cuando la palabra se repite en este artículo y casi no aparece en los demás.

[PANTALLA: animación de un salón con globos de diálogo: «pozole» grande, «comer» chiquito]

Una analogía. Imagina un salón donde todos hablan de comida. Si alguien dice «pozole» tres veces, sabes de qué habla. Pero si dice «comer» tres veces, no aprendes nada, porque todos lo dicen. TF-IDF le da mucho peso a «pozole» y casi nada a «comer».

[PANTALLA: tabla con renglones de artículos y columnas de palabras, casi todas las celdas en cero]

El resultado se llama matriz: una tabla con un renglón por artículo y una columna por palabra. Cada celda guarda el peso de esa palabra en ese artículo. Y casi todas valen cero. Es normal: cada artículo usa pocas de todas las palabras, y cero solo significa «este artículo no la menciona».

## 3. ¿Para qué lo usamos en NexuZ? (4:00)

[PANTALLA: diagrama del flujo con el paso «limpieza y TF-IDF» resaltado]

¿Y dónde entra esto en NexuZ? Es el paso dos del flujo. Primero la pregunta, luego la búsqueda en OpenAlex y, ahora, la limpieza y el TF-IDF. En el siguiente episodio, K-means va a agrupar los artículos por tema. K-means es otra herramienta que junta cosas parecidas, y para eso necesita números. Esta matriz se los da.

Y recuerda la frase de NexuZ: filtra y acerca, no juzga. Esta matriz no mide qué tan bueno es un artículo. Solo mide qué tan parecidos son los textos entre sí.

## 4. El código, línea por línea (5:00)

[PANTALLA: abrir `pasos/paso2_limpiar.py` en el editor; recorrido de código con anotaciones]

Abre el archivo `pasos/paso2_limpiar.py`. Es un texto con instrucciones de Python, de unas sesenta líneas. No hay que entenderlo todo de golpe: vamos por bloques, uno a la vez.

**Bloque 1: importar las herramientas.**
[PANTALLA: resaltar líneas 1 a 10]
Lo primero es sacar los utensilios. La palabra `import` significa «trae esta herramienta para que yo la use». `import re` trae las expresiones regulares, una forma compacta de describir patrones de texto. `nltk` nos da las listas de palabras vacías. Y de scikit-learn traemos el `TfidfVectorizer` y una función que quita acentos. La línea diez le dice a NLTK que busque sus listas dentro de la carpeta del proyecto. Así no hay que descargar nada de internet.

**Bloque 2: qué es una palabra.**
[PANTALLA: resaltar línea 13; mostrar ejemplos «heat» pasa, «co2» no]
Para ti una palabra es obvia. Para la computadora hay que definirla con una regla. Esta línea la escribe con una expresión regular, que se ve rarísima, pero no hace falta memorizarla. Dice algo sencillo: una palabra son tres letras o más seguidas, sin números. Así «heat» entra, pero «2023», «co2» o «de» se quedan fuera.

**Bloque 3: palabras que se ignoran.**
[PANTALLA: resaltar líneas 16 a 27]
Aquí está la lista DOMINIO. Una lista es una colección de cosas, una tras otra. Esta tiene palabras como «study», «results» o «paper», que salen en casi cualquier artículo científico y no dicen de qué trata.

Luego viene la función `lista_stopwords`. Una función es una receta con nombre que podemos usar cuando queramos. Esta receta junta tres listas: las palabras vacías en inglés, en español y las de dominio. Les quita acentos y las corta con el mismo patrón de antes, para que todo se limpie igual. En la demo salen cuatrocientas treinta y tres palabras ignoradas.

**Bloque 4: armar el texto de un artículo.**
[PANTALLA: resaltar líneas 30 a 33]
La función `texto` junta el título y el resumen de un artículo. Antes, borra la nota de derechos, esa que empieza con el símbolo de copyright. También reemplaza por espacios dos tipos de basura: las etiquetas como `<p>`, que vienen de las páginas web, y las fórmulas de LaTeX, que es el código con el que se escriben las matemáticas. Ninguna de las dos son palabras.

**Bloque 5: quitar repetidos.**
[PANTALLA: resaltar líneas 36 a 45]
Si buscas en varias fuentes, un artículo puede llegar dos veces. Esta función lo revisa por tres vías: el identificador de OpenAlex, el DOI y el título. El DOI es un número único que tiene cada artículo científico, como una CURP. Para el título, lo pasa a minúsculas y le quita acentos y signos, para que se reconozca aunque esté escrito distinto.

Después la función recorre los artículos de uno en uno. Si ninguna de las tres claves se había visto, el artículo se queda. Si alguna ya estaba, se descarta. Nos quedamos siempre con el primero.

**Bloque 6: el vectorizador y la matriz.**
[PANTALLA: resaltar líneas 48 a 57]
Y aquí está lo central. Creamos el `TfidfVectorizer`, la máquina de las cuentas, con cuatro decisiones.

Una: ignorar nuestras palabras vacías. Dos: considerar palabras sueltas y también pares de palabras, como «heat exchanger», porque el par dice más que cada palabra. Tres: descartar lo que sale en un solo artículo, porque no sirve para comparar. Y cuatro: suavizar el conteo, para que una palabra repetida veinte veces no pese veinte veces más.

La última línea, `fit_transform`, hace dos cosas. Primero aprende el vocabulario de todos los textos. Después los convierte en la matriz. Al final devuelve dos cosas: el vectorizador y la matriz.

## 5. Pruébalo tú (8:30)

[PANTALLA: terminal en la carpeta NexuZ]

Ahora corramos el demo, que es un programa corto hecho para mostrarte cada paso. Abre una terminal, esa ventana donde le escribes órdenes a la computadora, dentro de la carpeta NexuZ. Escribe el comando que aparece en pantalla y en el libro.

[PANTALLA: salida real de `salida.txt`, resaltando cada sección]

Primero: de cien artículos en la caché, cien quedan sin repetidos. Luego vemos un texto ya limpio. Después, la lista de palabras ignoradas.

Y mira esto: la matriz tiene cien renglones y mil novecientas cuarenta y cinco columnas. De casi doscientas mil celdas, solo nueve mil novecientas ochenta y cuatro tienen un valor. El resto es cero, como te dije.

[PANTALLA: la tabla pequeña de 3 documentos y 6 términos]

Y aquí la matriz pequeña, con tres artículos. «Optimization» vale cero en el primero, porque no la menciona. En el segundo y el tercero vale más de quince centésimas. Eso es lo que significa el peso: cuánto distingue una palabra a ese artículo.

## 6. Resumen (10:15)

[PANTALLA: viñetas del resumen, una por una]

Repasemos. La computadora necesita números, así que cada artículo se vuelve un renglón de una matriz. Antes se limpia: etiquetas, fórmulas, derechos, números y palabras vacías. TF cuenta cuánto sale una palabra en un artículo; IDF premia a las palabras raras en el conjunto. Con pares de palabras captamos expresiones como «heat exchanger». Y la función `vectorizar` devuelve la matriz que K-means va a usar en el próximo episodio.

## 7. Ejercicio y despedida (11:00)

[PANTALLA: texto del ejercicio]

Te dejo un ejercicio sencillo. En una copia del demo, cambia `min_df` de dos a cinco y vuelve a correr. Recuerda que `min_df` es el mínimo de artículos en que debe salir un término para quedarse. ¿Cuántas columnas tiene ahora la matriz? Antes de correrlo, piensa: ¿deberían ser más o menos? Si te equivocas, no pasa nada: así se aprende. La pista está en el libro.

[PANTALLA: enlace al archivo en GitHub y portada del episodio 06]

Todo el código está en el repositorio, el enlace va en la descripción. Gracias por acompañarme. En el siguiente episodio vamos a agrupar estos artículos por tema con K-means. Nos vemos ahí.

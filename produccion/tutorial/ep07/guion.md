# Guion del episodio 07: ¿Por qué apareció este artículo?

Voz cálida, primera persona, ritmo tranquilo. Duración estimada: 9 a 11 minutos (unas 1 500 palabras).

## 1. Apertura

[PANTALLA: cortinilla de terminal con el texto `$ nexuz episodio 07 --por-que`]

Hola, qué gusto tenerte de vuelta. Soy Zeus. En el episodio anterior vimos cómo el K-means reparte los artículos en grupos. Hoy toca algo que a mí me parece de lo más importante de NexuZ: poder contestar la pregunta «¿por qué me salió este artículo?».

[PANTALLA: una tarjeta de NexuZ con las palabras compartidas resaltadas]

Porque una lista que dice «este es el primero» sin explicar nada, pues es una caja negra. Y yo quiero que puedas ver qué hay dentro. No necesitas saber programar: vamos a leer 25 líneas, una por una, y yo te voy diciendo qué hace cada una. Vamos juntos.

## 2. ¿Qué es la similitud coseno?

[PANTALLA: dos flechas saliendo del mismo punto, con un ángulo entre ellas]

Empecemos por la idea, sin código. Imagina que cada texto es una flecha. Cada palabra del vocabulario es una dirección, y el peso de TF-IDF, lo que vimos en el episodio cinco, que es un número que dice qué tan importante es una palabra en un texto, dice cuánto se estira la flecha hacia esa dirección.

Si dos textos hablan de lo mismo, sus flechas apuntan hacia el mismo lado. Si hablan de cosas distintas, apuntan a lados distintos. La similitud coseno mide el ángulo entre las dos flechas: uno si apuntan igual, cero si no tienen nada en común.

Por cierto, en la computadora a cada flecha de estas le llamamos vector. No te asustes con la palabra: es nada más una lista de números, uno por cada palabra del vocabulario.

[PANTALLA: animación de dos playlists con canciones en común]

Una analogía de todos los días: dos playlists. Cada canción tiene tu calificación del uno al diez. Para saber qué tan parecidas son, multiplicas las calificaciones de las canciones que están en las dos, y sumas. Si una canción solo está en una playlist, no aporta nada.

Y aquí viene lo bonito. Si las dos flechas miden exactamente uno de largo, decimos que están normalizadas: las ajustamos a un mismo largo para compararlas con justicia. Entonces el coseno es nada más multiplicar palabra por palabra y sumar. Cada multiplicación es el aporte de una palabra.

La similitud es una suma… y una suma se puede desarmar en sumandos. Eso es lo que vamos a enseñar.

## 3. ¿Para qué lo usamos en NexuZ?

[PANTALLA: diagrama del flujo de NexuZ con el paso 4 iluminado]

Esto entra en el paso cuatro del flujo, justo después de limpiar el texto y agrupar. Cuando NexuZ te muestra una tarjeta, te dice dos cosas: qué palabras de tu pregunta comparte ese artículo, y qué puesto tiene dentro de su grupo, donde uno es el más típico.

Todo eso lo calcula una sola función, `explicar`, del archivo `paso4_explicar.py`. Una función es una receta con nombre: la escribes una vez y la usas cada vez que la necesitas.

Y te recuerdo la frase de siempre: NexuZ filtra y acerca, no juzga. Que un artículo tenga mucha similitud solo quiere decir que comparte palabras con tu pregunta. No quiere decir que sea mejor, ni más confiable.

## 4. El código, línea por línea

[PANTALLA: el archivo `pasos/paso4_explicar.py` completo, con números de línea]

Aquí está el archivo. Son 25 líneas, y lo vamos a recorrer por bloques. Si una palabra te suena rara, tranquilo: la explico en el momento, y con verla en acción un par de veces se te queda.

### Bloque 1: importar las herramientas

[PANTALLA: resaltar líneas 1 a 3]

La primera línea, entre comillas triples, es un texto de presentación. Python no lo ejecuta; es para que nosotros sepamos qué hace el archivo.

Luego dos importaciones. `import numpy as np`: numpy es una biblioteca para trabajar con números en bloque, vectores y matrices. Le ponemos el apodo `np` para escribir menos. Y `import pandas as pd`: pandas es la biblioteca de tablas; aquí la usamos para ordenar artículos dentro de su grupo.

### Bloque 2: la función

[PANTALLA: resaltar líneas 6 a 9]

La línea seis define la función `explicar`, o sea, escribe la receta. Todavía no la cocina: la receta corre hasta que alguien la llama. Recibe cinco ingredientes.

`X` es la tabla de TF-IDF, con un renglón por artículo. `Xg` es la misma tabla, pero sin las columnas de las palabras de tu pregunta. `vec` es el vectorizador, la herramienta que convirtió los textos en números. `terminos` son las palabras de tu pregunta. Y `km` es el K-means ya entrenado, el que hizo los grupos.

Las tres líneas siguientes son el docstring, la explicación escrita dentro de la función. Dicen justo lo que platicamos. La consulta, o sea tu pregunta, se vuelve un vector y se normaliza. Como los renglones de X también miden uno, el coseno es el producto punto: multiplicar y sumar. Y cada sumando es el aporte de una palabra.

### Bloque 3: el vector de la consulta

[PANTALLA: resaltar líneas 10 a 13, mostrando un vector con ceros y unos números]

Línea diez: `columnas`. `vec.vocabulary_` es un diccionario que dice en qué columna vive cada palabra. Aquí buscamos la columna de cada palabra de tu pregunta.

Línea once: creamos `q`, un vector lleno de ceros, del mismo ancho que el vocabulario. Piensa en una hoja con una casilla por cada palabra, todas en blanco. `q` va a ser tu pregunta convertida en números.

Línea doce: en las casillas de las palabras de tu pregunta, ponemos su idf. Recuerda que el idf mide qué tan rara es una palabra en la colección, y las raras pesan más. Tu pregunta es corta y no tiene frecuencia propia, así que usamos solo el idf.

Línea trece: dividimos `q` entre su longitud para que mida uno. Con eso ya quedó normalizada, igual que los renglones de X.

### Bloque 4: el aporte de cada palabra

[PANTALLA: resaltar líneas 15 a 20; animar la tabla multiplicándose renglón por renglón]

La línea quince es el corazón del episodio. `X.multiply(q)` multiplica cada renglón de X por `q`, casilla por casilla. Cada celda que sale es el peso de esa palabra en el artículo, por su peso en tu pregunta. O sea, el aporte de una palabra. Como `q` solo tiene números en las palabras de tu pregunta, todo lo demás queda en cero.

Línea dieciséis: `eliminate_zeros` borra esos ceros de la memoria. Así el programa solo recuerda las palabras que el artículo comparte con tu pregunta, como dice el comentario.

Línea diecisiete: sumamos los aportes de cada renglón. Esa suma es la similitud coseno de cada artículo. Sale un número por artículo.

Línea dieciocho: guardamos los nombres de las columnas. Así podemos traducir un número de columna a la palabra de verdad.

Las líneas diecinueve y veinte van juntas: son una sola instrucción escrita en dos renglones. Para cada artículo armamos un diccionario, que es una lista de parejas: la palabra y su aporte, redondeado a tres decimales. Esa es la respuesta a «¿por qué apareció?».

### Bloque 5: el puesto dentro del grupo

[PANTALLA: resaltar líneas 22 a 25]

La línea veintidós es un comentario. Dice que el puesto uno es el artículo más cercano al centroide. El centroide es el centro del grupo, como el punto medio de una bolita de artículos, así que el más cercano es el más típico.

Línea veintitrés: `km.transform` da la distancia de cada artículo a cada centroide. Con `min` nos quedamos con la menor, que es la de su propio grupo.

Línea veinticuatro: separamos por grupo, ordenamos por distancia y numeramos: uno, dos, tres. El `first` sirve para que nadie quede empatado.

Y la última línea devuelve tres cosas: la similitud, el por qué, y el puesto. Con eso la página arma cada tarjeta.

## 5. Pruébalo tú

[PANTALLA: terminal; escribir el comando y mostrar la salida]

Ahora te toca a ti. Abre la terminal, que es la ventana donde le escribes órdenes a la computadora. Colócate en la carpeta de NexuZ y escribe: `.venv\Scripts\python.exe produccion\tutorial\ep07\demo.py`. Usa solo la caché de la consulta de geotermia, o sea, una copia guardada de los resultados, así que no necesita internet.

[PANTALLA: salida real de `salida.txt`, resaltar el primer artículo con sus aportes]

Mira el primer artículo: similitud 0.239. Y debajo, cada palabra con su aporte. Las que más pesan son «exchangers» y «heat exchangers», con 0.068 cada una. Si sumas los aportes te sale 0.238; la diferencia de una milésima es solo el redondeo.

[PANTALLA: resaltar la sección 4 de la salida]

Y mira esto: 99 de 100 artículos comparten alguna palabra con la consulta. El que no, un artículo en turco, tiene similitud cero y su explicación sale vacía. Es honesto: NexuZ no inventa una razón donde no la hay.

## 6. Resumen

[PANTALLA: viñetas]

Repasemos. La similitud coseno mide el ángulo entre dos vectores. Con vectores que miden uno, es la suma de peso en el artículo por peso en la consulta, palabra por palabra. Cada sumando es el aporte de una palabra, y así decimos por qué apareció un artículo. El puesto en el grupo sale de la distancia al centroide. Y, otra vez: NexuZ filtra y acerca, no juzga.

## 7. Ejercicio y cierre

[PANTALLA: `demo.py` con la línea de `orden[:3]` resaltada]

Tu ejercicio: abre `demo.py`, cambia el tres por un cinco y corre otra vez. Mira los cinco artículos más parecidos y fíjate qué palabra aporta más en cada uno. Si te atoras, solo cambia ese número, guarda y corre el mismo comando. Y si algo sale raro, no pasa nada: vuelve a poner el tres y empezamos de nuevo.

[PANTALLA: portada del siguiente episodio]

Gracias por acompañarme. En el próximo episodio vamos con el LLM local, que escribe la pregunta de enfoque. Nos vemos ahí.

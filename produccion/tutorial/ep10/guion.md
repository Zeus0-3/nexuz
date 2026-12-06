# Guion del episodio 10: «El mapa de conceptos y la lista MMR»

Duración estimada: 10 a 12 minutos. Voz cálida, primera persona, sin prisa. Las indicaciones `[PANTALLA: …]` son para la edición.

## 0. Cortinilla y bienvenida

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 10 --grafo-mmr»]

Hola, qué gusto verte otra vez. Soy Zeus, y este es el episodio diez de «NexuZ desde cero». Es el último paso del flujo de la aplicación.

En el episodio anterior vimos cómo NexuZ te explica por qué le apareció cada artículo, es decir, qué palabras lo acercan a tu pregunta. Hoy vamos a hacer dos cosas con los artículos que tú dejaste: un mapa de conceptos, que son bolitas unidas por rayitas, y una lista de lectura corta que sea relevante, pero que no repita lo mismo diez veces.

Y como siempre: no necesitas saber programar. Vamos despacito y yo te acompaño.

## 1. ¿Qué es un grafo y qué es MMR?

[PANTALLA: dibujo de un mapa de metro; estaciones resaltadas como bolitas y vías como rayitas]

Imagina el mapa del metro. Cada estación es una bolita y cada tramo de vía es una rayita que une dos estaciones. A eso las matemáticas le llaman grafo. En NexuZ a la bolita le decimos nodo y a la rayita le decimos nexo.

[PANTALLA: nodo central «tu pregunta» con conceptos alrededor]

Un nodo es un concepto: una palabra, o un par de palabras, que aparece en tus artículos. Hay un nodo especial, el cero, que es tu pregunta y va en el centro.

Y un nexo une dos conceptos que salen juntos en los mismos artículos. A eso se le llama co-ocurrencia. Suena elegante, pero es muy simple: ocurrir juntos. Son dos amigos que siempre llegan a la misma fiesta. Si cada vez que aparece uno aparece el otro, su rayita es fuerte.

[PANTALLA: maraña de rayas, luego el mismo mapa con solo 3 rayas por bolita]

Un detalle: si uniéramos cada concepto con todos los demás, saldría una maraña imposible de leer. Por eso cada concepto se une solo con sus tres compañeros más fuertes.

[PANTALLA: menú de fiesta con cinco pasteles de chocolate tachados y luego uno de chocolate, uno de fresa y uno de limón]

Ahora, MMR. Son las siglas en inglés de «relevancia marginal máxima», una idea de Carbonell y Goldstein de mil novecientos noventa y ocho. Piensa en armar el menú de una fiesta: no sirves cinco pasteles de chocolate aunque el chocolate sea lo más rico. Escoges uno de chocolate, uno de fresa y uno de limón.

MMR hace eso con los artículos. Escoge primero el más relevante y, en cada turno siguiente, prefiere uno que sea relevante, pero distinto de los que ya escogió.

[PANTALLA: perilla con la etiqueta «lambda = 0.7»]

Cuando digo «relevante» quiero decir «se parece mucho a tu pregunta». Eso ya lo medimos en episodios anteriores con un número entre cero y uno: mientras más cerca de uno, más se parecen.

Y hay una perilla, la letra griega lambda. Es un número entre cero y uno que decide qué pesa más. Si vale uno, solo importa lo relevante. Si vale cero, solo importa lo distinto. NexuZ la deja en cero punto siete: setenta por ciento relevancia y treinta por ciento novedad.

## 2. ¿Para qué lo usamos en NexuZ?

[PANTALLA: diagrama del flujo con el último paso iluminado]

Esto entra al final del flujo, justo antes de exportar tus archivos. El mapa se dibuja solo con los artículos que dejaste en las tarjetas, y te muestra de qué hablan juntos. La lista de lectura llama a MMR con diez como valor normal, para que tus primeras lecturas cubran varias ideas.

Y te recuerdo la frase central de NexuZ: filtra y acerca, no juzga. El mapa y la lista no te dicen qué artículo es mejor. Solo te ayudan a decidir por dónde empezar a leer.

## 3. El código, línea por línea

[PANTALLA: abrir v3/conceptos.py en el motor de recorrido de código]

Vamos al código. Primero el archivo conceptos punto py. Si algo no te suena, no pasa nada: voy a explicar cada palabra rara en cuanto aparezca. Y recuerda que una tabla de números es como una hoja de Excel: filas y columnas. Aquí, cada fila es un artículo y cada columna es una palabra.

[PANTALLA: líneas 1 y 2]

Arriba, una nota que dice de qué trata el archivo, y la herramienta numpy, que hace las cuentas con tablas de números. La importamos con el apodo «np».

[PANTALLA: líneas 5 a 7]

Luego definimos la función «grafo». Una función es una receta con nombre: recibe ingredientes y devuelve un platillo. Los ingredientes son seis. La tabla de pesos TF-IDF, que dice qué tanto importa cada palabra en cada artículo. El vectorizador, que sabe qué palabra corresponde a cada columna. Los documentos que dejaste. El grupo de cada uno, el que encontró K-means. Tu pregunta. Y un máximo de conceptos, que por defecto es cuarenta. El platillo es un diccionario, o sea una libreta con etiquetas, que trae los nodos y los nexos.

[PANTALLA: líneas 8 a 12, resaltando una por una]

Aquí nace la lista de conceptos. La línea ocho se queda con tus documentos y los convierte en unos y ceros: uno si el documento tiene el término, cero si no. Ya no importa cuánto pesa, solo si aparece.

La nueve suma cada columna: así sabemos en cuántos de tus documentos sale cada término. La diez los ordena del que más aparece al que menos, se queda con los primeros cuarenta y descarta los que no aparecen en ninguno. La once pide los nombres de los términos, para pasar de un número a una palabra. Y la doce prepara la lista de grupos.

[PANTALLA: líneas 13 a 17]

Ahora los nodos. Primero el nodo cero: tu pregunta, con tamaño igual al número de documentos. Luego, por cada concepto, buscamos en qué documentos sale, vemos en qué grupo de K-means sale más, y agregamos su nodo con su palabra, su tamaño y su grupo. El grupo decide el color de la bolita.

[PANTALLA: líneas 18 y 19]

Los primeros nexos unen la consulta con cada concepto. Mientras más frecuente el término, más corta la rayita.

[PANTALLA: líneas 20 y 21]

Y ahora la co-ocurrencia. En la línea veinte multiplicamos nuestra tabla de unos y ceros por ella misma, pero acostada: las filas pasan a ser columnas. Esa multiplicación hace por nosotros una cuenta enorme. Cada casilla del resultado dice cuántos documentos tienen a la vez dos conceptos. En la veintiuno ponemos ceros en la diagonal, para que un concepto no se elija a sí mismo como su mejor amigo.

[PANTALLA: líneas 22 a 28]

Después, para cada concepto, ordenamos a los demás de mayor a menor coincidencia y nos quedamos con los tres primeros. Solo los unimos si comparten al menos dos documentos, para no unir cosas que coincidieron por casualidad. Guardamos cada pareja con el número menor primero, para que la pareja dos–cinco y la cinco–dos sean la misma y no salgan repetidas. Al final devolvemos los nodos y los nexos, listos para la biblioteca vis-network que dibuja el mapa.

[PANTALLA: abrir v3/aprender.py, función mmr, líneas 19 a 24]

Pasemos a MMR, en el archivo aprender punto py. La función recibe la similitud de cada documento con tu pregunta, la tabla, cuántos quieres, y lambda, que por defecto es cero punto siete.

Lo primero es medir qué tanto se parece cada documento a cada otro. Hacemos cuatro pasos. Uno: convertimos la tabla en números comunes. Dos: imaginamos cada documento como una flecha y calculamos su longitud. Tres: dividimos cada flecha entre su longitud, para que todas midan lo mismo y solo importe hacia dónde apuntan, es decir, de qué habla el documento. Cuatro: multiplicamos la tabla por su transpuesta, que es la misma tabla acostada.

El resultado, la variable «entre», dice qué tan parecidos son dos documentos: uno si son idénticos, cero si no comparten nada. Eso es el coseno, que ya vimos en episodios anteriores.

[PANTALLA: líneas 25 a 30, resaltando una por una]

Ahora el ciclo. Un ciclo es una instrucción que se repite, como «para cada plato de la mesa, lávalo». Empezamos con la lista de elegidos vacía y la lista del resto con todos los documentos. Mientras falten elegidos, repetimos lo siguiente.

Primero, calculamos un puntaje para cada candidato. Es un premio por parecerse a tu pregunta, menos un castigo por parecerse a algo que ya elegimos. En fórmula: lambda por su parecido con tu pregunta, menos uno menos lambda por su mayor parecido con alguno de los ya elegidos. En el primer turno todavía no hay elegidos, así que no hay castigo.

Después, escogemos el puntaje más alto, lo sacamos del resto, y lo agregamos a los elegidos. Al final devolvemos la lista.

Relevante, menos repetido. Esa es toda la idea.

## 4. Pruébalo tú

[PANTALLA: terminal con el comando .venv\Scripts\python.exe produccion\tutorial\ep10\demo.py]

Ahora vamos a correrlo. Desde la carpeta principal escribe: punto venv, diagonal invertida, Scripts, diagonal invertida, python punto exe, y la ruta del demo del episodio diez. No usa internet: lee la caché de la consulta de geotermia.

[PANTALLA: salida.txt, sección 1]

En la primera parte vemos el mapa con ocho conceptos. Fíjate que todos tienen tamaño nueve o diez, o sea que salen en nueve o diez de los diez artículos, y están en el mismo grupo. Es porque en este ejemplo simulamos que dejaste los diez artículos más parecidos a la consulta, y todos comparten casi las mismas palabras. Con tarjetas que tú dejes, el mapa sería más variado. Salen dieciocho nexos entre conceptos, y no veintiocho, porque cada uno tiene como máximo tres compañeros.

[PANTALLA: salida.txt, sección 2]

En la segunda parte, tres documentos de juguete. El cero y el uno son casi iguales. Con lambda uno, MMR elige el cero y el uno. Con cero punto siete elige el cero y el dos: cambia el uno por uno un poco menos relevante, pero distinto.

[PANTALLA: salida.txt, sección 3]

Y en la tercera parte, con artículos reales de geotermia, la lista MMR y el top diez por similitud comparten nueve de diez. Son casi iguales, y el parecido promedio entre sí también. Esto me parece importante decirlo con honestidad: en una consulta tan específica, MMR cambia poco. Mi suposición, que no probé, es que ayuda más cuando los documentos relevantes se repiten mucho. Y todavía no tenemos resultados de la evaluación con expertos, así que no te voy a prometer más de lo que sé.

## 5. Resumen y ejercicio

[PANTALLA: viñetas del resumen, una por una]

Resumamos. Un grafo es un conjunto de nodos unidos por nexos. Dos conceptos se unen cuando co-ocurren, es decir, comparten al menos dos de tus documentos. Cada concepto se une solo con sus tres compañeros más fuertes. El color es el grupo donde más aparece y el tamaño es en cuántos documentos sale. MMR arma la lista de lectura con relevante menos repetido, con lambda de cero punto siete.

[PANTALLA: texto del ejercicio]

Tu ejercicio: en el demo, cambia lambda de cero punto siete a cero punto nueve en la sección dos, y corre otra vez. ¿Qué lista sale? Te doy una pista: haz la cuenta a mano para el documento uno y el dos, después de elegir el cero. Con papel y lápiz, sin miedo; son dos multiplicaciones y una resta por cada documento.

[PANTALLA: enlace al repositorio https://github.com/zeus0-3/nexuz]

El código completo está en GitHub, en el repositorio zeus0-3 diagonal nexuz. Con esto cerramos el recorrido por las piezas del flujo. Gracias por acompañarme, y nos vemos en el siguiente episodio.

[PANTALLA: cortinilla final con licencia: código GPL-3.0, contenidos CC BY-SA 4.0, © 2026 Zeus Neory López Flores]

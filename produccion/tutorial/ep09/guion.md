# Guion — Episodio 09: Tarjetas y Rocchio: aprender de lo que eliges

Duración estimada: 10–11 minutos (unas 1,500 palabras a ritmo tranquilo). Voz cálida, primera persona.

## Apertura

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 09 --rocchio»]

Hola, ¿cómo estás? Qué gusto verte otra vez. Soy Zeus. En el episodio anterior le pedimos al modelo de lenguaje local una sola pregunta de enfoque, y tú elegiste una de sus opciones. Hoy vamos a lo más bonito de la app: las tarjetas.

[PANTALLA: tarjetas de artículos con botones «dejar» y «tirar»]

NexuZ te va a enseñar tarjetas. Cada tarjeta es un artículo resumido, como una ficha de biblioteca. Tú decides cuáles dejas y cuáles tiras. El programa aprende de eso y te enseña tarjetas cada vez más cercanas a lo que buscas. Lo hace con una fórmula de 1971 que cabe en cuatro líneas de código. Y si nunca has programado, no te preocupes: la explicamos con flechas, paso a paso.

## ¿Qué es un vector y qué es Rocchio?

[PANTALLA: una taquería dibujada; el taquero y un globo de diálogo «como el pastor, pero menos picoso»]

Imagina que estás en una taquería y le dices al taquero: «quiero algo como el pastor, pero menos picoso». Él no te pide una fórmula. Toma lo que pediste, lo mezcla con lo que te gustó antes y se aleja de lo que dejaste en el plato. Eso, en esencia, es Rocchio.

Una computadora no entiende lo que es «picoso» ni lo que es «parecido». Pero los números sí los entiende. Por eso tenemos que convertir las ideas en números. Y aquí aparece la primera palabra nueva: vector.

[PANTALLA: una flecha en un plano; luego varias flechas, cada una con su lista de números]

Un vector es una lista ordenada de números. Una forma fácil de verlo es como una flecha que apunta hacia cierto lado. En NexuZ, cada artículo es una flecha con un número por cada palabra. Ese número viene de TF-IDF, lo vimos en el episodio cinco: mientras más característica es una palabra para el artículo, más grande es su número. Y tu consulta, o sea, lo que escribiste para buscar, también es una flecha. Los artículos cuya flecha apunta casi igual que la tuya son los más parecidos.

[PANTALLA: tres flechas verdes y una flecha de la consulta; aparece su punto medio]

Segunda palabra: promedio de vectores. Si juntas varias flechas y sacas su punto medio, obtienes una flecha que resume al grupo. Es el promedio de toda la vida, el que sacas con tus calificaciones, solo que hecho palabra por palabra.

[PANTALLA: la flecha de la consulta se desliza hacia las verdes y se aleja de las rojas]

Y tercera: Rocchio. Es una receta para mover la flecha de tu consulta. La acercas al promedio de lo que dejaste y la alejas un poquito del promedio de lo que tiraste. La propuso J. J. Rocchio en 1971. Hoy se estudia como una técnica clásica de retroalimentación de relevancia, que suena complicado, pero quiere decir solo esto: usar tus reacciones para mejorar la búsqueda. Ojo: en la app, tu consulta ya trae además un poco del centro del grupo que elegiste y unas pistas de tu intención [probado: v3/flujo.py].

[PANTALLA: la fórmula q nueva = alfa por q + beta por promedio de dejados − gamma por promedio de tirados]

La fórmula dice: consulta nueva, igual a alfa por tu consulta, más beta por el promedio de lo dejado, menos gamma por el promedio de lo tirado. Alfa, beta y gamma son pesos. Piénsalos como perillas de volumen: dicen cuánto cuenta cada parte.

En NexuZ, alfa vale uno: tu consulta cuenta completa. Beta vale cero punto setenta y cinco: lo que dejas jala fuerte. Y gamma vale cero punto quince: lo que tiras empuja poco.

Al final, cualquier número negativo se vuelve cero. Porque una palabra puede dejar de importar, pero no puede importar al revés.

## ¿Para qué lo usamos en NexuZ?

[PANTALLA: diagrama del flujo con el paso «tarjetas en tres rondas» iluminado]

Vamos a ubicarnos en el flujo. Pregunta, búsqueda, limpieza y TF-IDF, K-means, pregunta de enfoque, y ahora, las tarjetas en tres rondas.

La ronda uno es a ciegas. ¿Qué quiere decir eso? Que tú no sabes de dónde viene cada tarjeta, y es a propósito. Salen de tres formas distintas de ordenar los artículos, y vienen revueltas. Así, después se puede medir cuál orden funcionó mejor, sin que nadie haga trampa sin querer.

[PANTALLA: la ronda 1 marcada; aparecen diez tarjetas nuevas en la ronda 2]

En cuanto marcas esa ronda, entra Rocchio. Calcula tu consulta nueva, y NexuZ te muestra diez tarjetas que todavía no habías visto, las más cercanas a esa flecha. Y una segunda función, el aviso de ronda, te dice con palabras qué aprendió: estas palabras suben, estas otras bajan. Por cierto, una función es solo un pedacito de código con nombre que hace una tarea.

Y te recuerdo la idea central de todo el proyecto: NexuZ filtra y acerca, no juzga. Rocchio no sabe si un artículo es bueno. Solo se acerca a lo que tú dijiste que te sirve.

## El código, línea por línea

[PANTALLA: VS Code con v3/aprender.py abierto; se resalta el encabezado, líneas 1 a 4]

Ahora sí, el código. No te asustes: vamos despacio, una línea a la vez. Abrimos el archivo v3/aprender.py. Tiene también dos funciones más, mmr y pozo_tarjetas, pero esas las dejamos para otro episodio. Hoy vemos el encabezado y tres funciones.

El archivo empieza con una nota entre comillas triples que dice de qué trata. Python no la ejecuta; es solo para quien lea. Después importamos numpy. Una biblioteca es una caja de herramientas que alguien más ya construyó, y numpy sirve para trabajar con listas de números como si fueran flechas y tablas. Le ponemos el apodo «np» para escribir menos. La última línea del encabezado trae dos funciones del paso seis que usa pozo_tarjetas; las nuestras no las necesitan.

[PANTALLA: resaltar líneas 7 a 10, la función _media]

Primera función: _media. Recibe la tabla con todos los artículos y los números de las filas que nos interesan. El guion bajo del inicio es una costumbre: avisa que es una ayudante interna.

La línea nueve convierte la tabla en una tabla normal de decimales. Fíjate: la tabla de TF-IDF es casi toda ceros, así que se guarda de forma compacta para que ocupe poco espacio. Si la tabla sabe expandirse, la expandimos con «todense». Así, lo que sigue siempre trabaja con el mismo tipo de tabla.

La línea diez es el promedio. Si nos pasaron filas, toma esas filas y promedia columna por columna. Si la lista viene vacía, devuelve una fila de ceros, para no dividir entre cero. En el ejemplo del demo, el promedio de las filas cero y dos da punto noventa y cinco, punto cero cinco, cero.

[PANTALLA: resaltar líneas 13 a 16, la función rocchio]

Segunda función, la estrella: rocchio. Recibe la consulta q, la tabla, los artículos dejados, los tirados, y los tres pesos: alfa, beta y gamma, con los valores que ya dijimos. Los pesos son opcionales: ya traen un valor puesto, y si tú no lo cambias, se usa ese.

La línea quince es la fórmula completa, tal cual la escribimos hace un rato: alfa por la consulta, más beta por la media de los dejados, menos gamma por la media de los tirados. Una sola línea.

Y la línea dieciséis es el recorte: «np.clip» convierte todo lo menor que cero en cero. En el ejemplo, uno, cero punto setenta y cinco, menos cero punto quince, se vuelve uno, cero punto setenta y cinco, cero. Sin negativos.

[PANTALLA: resaltar líneas 33 a 39, la función aviso_ronda]

Tercera función: aviso_ronda. Recibe la tabla; el vectorizador, que es el objeto del episodio cinco que sabe qué palabra es cada columna; los dejados; los tirados; y un número k, que dice cuántas palabras mostrar de cada lado. Si no lo cambias, son cinco.

En la línea treinta y cinco restamos: promedio de los dejados menos promedio de los tirados, palabra por palabra. Un número positivo grande significa «aparece mucho en lo que dejaste y poco en lo que tiraste». Uno negativo grande, lo contrario.

La treinta y seis pide los nombres de las palabras, en el mismo orden que las columnas. La treinta y siete ordena las posiciones de mayor a menor diferencia; el signo menos delante invierte el orden normal.

Y las líneas treinta y ocho y treinta y nueve arman la respuesta. En «suben» tomamos las primeras k posiciones y nos quedamos con las que tienen diferencia mayor que cero. En «bajan» damos la vuelta a la lista y tomamos las más negativas, las menores que cero. El resultado es un diccionario con dos listas de palabras.

## Pruébalo tú

[PANTALLA: terminal; se escribe `.venv\Scripts\python.exe produccion\tutorial\ep09\demo.py` y aparece la salida]

Ahora te toca a ti. Un demo es un programita de demostración, hecho para que veas el código funcionar. Abre la terminal de PowerShell en la carpeta de NexuZ y escribe lo que ves en pantalla. No usa internet: lee los artículos de geotermia que ya están en la caché, que es una copia guardada de una búsqueda anterior.

La parte uno repite el ejemplo de tres números. Fíjate cómo el menos cero punto quince se volvió cero.

La parte dos usa los cien artículos reales. Ojo: aquí simulé a una persona. «Dejé» los tres artículos donde más pesa la palabra «simulation», y «tiré» tres donde menos pesa «soil». Lo hice por una regla, no por gusto, para que el demo siempre dé lo mismo. Mira cómo cambian los pesos de la consulta: «heat exchanger» pasa de cero punto trescientos noventa y dos a cero punto cuatrocientos veintitrés.

Y la parte tres es el aviso de ronda: entre las palabras que suben aparece «simulation», justo la que usamos para elegir lo dejado. Eso es aprender de lo que eliges.

## Resumen

[PANTALLA: lista de viñetas que aparece una por una]

Repasemos. Un vector es una lista de números, y verlo como flecha ayuda a entender qué es parecido. La función _media saca el punto medio de unos artículos. Rocchio mueve la consulta: alfa por la consulta, más beta por lo dejado, menos gamma por lo tirado, con uno, cero punto setenta y cinco y cero punto quince, y sin negativos. El aviso de ronda te cuenta qué palabras suben y cuáles bajan. Y recuerda: la ronda uno es a ciegas, las rondas dos y tres usan Rocchio, y NexuZ filtra y acerca, no juzga.

## Ejercicio

[PANTALLA: demo.py con la línea `col_sim, col_suelo = ...` resaltada]

Un ejercicio sencillo. En demo.py, cambia la palabra «simulation» por «temperature» en la línea que empieza con «col_sim». Corre el demo otra vez y mira qué palabras suben ahora. La pista: solo cambia el texto entre comillas; lo demás se ajusta solo, porque los dejados se calculan a partir de esa palabra. Y tranquilo: si algo sale raro, vuelves a escribir «simulation» y todo queda como antes.

## Cierre

[PANTALLA: enlace al repositorio y el título del siguiente episodio]

El código y el libro están en el repositorio de NexuZ, el enlace queda en la descripción. En el siguiente episodio vemos el grafo de conceptos y la lista de lectura con MMR, para que de todo lo que dejaste salga una lista corta y variada. Gracias por acompañarme. Nos vemos pronto.

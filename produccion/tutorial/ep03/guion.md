# Guion · Episodio 03 · Primera búsqueda en OpenAlex

Duración estimada: 10–12 minutos (≈1 500 palabras a ritmo tranquilo). Voz cálida, primera persona.

## 0. Cortinilla

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 03 --openalex»]

Hola, soy Zeus, y este es el episodio tres de «NexuZ desde cero». Hoy vamos a hacer algo muy emocionante: nuestra primera búsqueda de artículos científicos. Y lo vamos a hacer sin prisa, línea por línea. Si nunca has programado, quédate: aquí nadie se queda atrás.

## 1. Dónde nos quedamos

[PANTALLA: título «Primera búsqueda en OpenAlex»; después, recuerdo del diagrama de una API del episodio 02]

En el episodio anterior vimos qué es una API. Te acuerdas: una ventanilla por la que un programa le pide cosas a otro por internet. Hoy usamos una de verdad. Se llama OpenAlex, y es un catálogo abierto de obras académicas.

## 2. ¿Qué es una petición web y qué es OpenAlex?

[PANTALLA: animación de una biblioteca: una persona en el mostrador, una pila de fichas que regresa]

Imagina que entras a una biblioteca enorme. Le dices a la persona del mostrador: «Quiero artículos sobre intercambiadores de calor tierra-aire». Ella camina por los pasillos y regresa con una pila de fichas.

Una petición web es exactamente eso. Nuestro programa es quien pregunta, OpenAlex es el mostrador, y las fichas llegan como texto.

[PANTALLA: ejemplo JSON en pantalla: {"anio": 2015, "idioma": "en"}]

Ese texto viene en un formato que se llama JSON. Piénsalo como una libreta de «nombre: valor». Aquí dice: el año es 2015 y el idioma es inglés. Python sabe leerlo y lo convierte en diccionarios y en listas. Un diccionario es como una agenda: la llave es el nombre y el valor es el teléfono. Una lista son cosas en orden, como una lista del súper.

Para hacer la petición vamos a usar una biblioteca que se llama httpx. Una biblioteca es un conjunto de herramientas que alguien ya hizo. Nosotros las traemos a nuestro programa para no empezar de cero.

[PANTALLA: diagrama con tres etiquetas: «consulta», «por página», «campos» saliendo hacia OpenAlex]

A la petición le añadimos parámetros. Son los datos de la solicitud: qué buscamos, cuántos resultados queremos por página y qué campos nos interesan. También podemos poner un filtro, por ejemplo: «solo obras que tengan resumen».

Y hay un detalle curioso. OpenAlex no nos manda el resumen como un párrafo. Nos lo manda como un índice invertido. Piensa en el índice que está al final de un libro: dice en qué páginas aparece cada palabra. Pues aquí es igual: para cada palabra, la lista de lugares del texto donde aparece.

[PANTALLA: {"La": [0], "tierra": [1], "enfría": [2], "el": [3], "aire": [4]} y debajo «La tierra enfría el aire»]

Es como si en vez de darte el texto, te dijeran: «la palabra *tierra* está en el lugar uno». Parece un rompecabezas, ¿verdad? Más adelante lo armamos de vuelta.

## 3. ¿Para qué lo usamos en NexuZ?

[PANTALLA: diagrama del flujo de NexuZ con el primer paso, «búsqueda en OpenAlex», resaltado]

Este es el primer paso del flujo. NexuZ recibe tu pregunta, se la hace a OpenAlex y se trae unos cien artículos, con título, autores, año, enlace y resumen. Todo lo demás trabaja con esa lista: limpiar el texto, agrupar, hacer el mapa.

Y recuerda la idea central: NexuZ filtra y acerca, no juzga. Aquí solamente reunimos la materia prima.

Hoy leemos dos archivos: pasos, paso1_buscar.py, que es la versión original, y v3, fuentes, openalex.py, que es la de la app y añade filtros.

## 4. El código, línea por línea

### 4.1 Las importaciones

[PANTALLA: paso1_buscar.py, líneas 1 a 10, resaltando una línea a la vez]

Empezamos arriba. La primera línea, entre comillas triples, es una nota. Python no la ejecuta; es solo para las personas. Dice que este archivo busca artículos en OpenAlex y guarda una copia local para no pagar dos veces. A esa copia guardada le llamamos caché, como cuando anotas en tu libreta un teléfono para no volver a buscarlo.

Después vienen los «import», que significa «trae». Trae hashlib, que convierte texto en una huella de letras y números. Trae json, para leer y escribir ese formato. Trae os, para hablarle al sistema operativo, o sea, a Windows. Y de datetime, solo la fecha de hoy.

Luego, httpx, el que toca la puerta de OpenAlex. De dotenv, una función que lee un archivo llamado punto env, donde guardamos la clave, como una contraseña personal que identifica nuestra cuenta. Y de nuestro propio paquete, la ruta de la carpeta principal de NexuZ. La ruta es simplemente la dirección de esa carpeta en la computadora.

### 4.2 La configuración

[PANTALLA: líneas 12 a 16]

Aquí preparamos cuatro datos. Una variable, por cierto, es una cajita con nombre donde guardamos algo. Primero leemos el archivo punto env. Después, la variable CLAVE. Es opcional: si no existe, queda vacía. Según el comentario del código, sin clave hay diez centavos de dólar al día por red.

CACHE es la carpeta donde guardaremos cada búsqueda. URL es la dirección de OpenAlex para obras. Y CAMPOS es un texto con los ocho campos que pedimos: id, doi, título, año, autores, ubicación, idioma y el índice invertido del resumen.

### 4.3 Reconstruir el resumen

[PANTALLA: líneas 19 a 24; animación: palabras sueltas con su número que se ordenan y forman una frase]

Ahora la parte más bonita. La función reconstruir_resumen recibe el índice invertido.

Primero hacemos una pregunta con un «if», que quiere decir «si». Si el índice está vacío, regresa un texto vacío. Hay obras sin resumen y no queremos que el programa truene.

Después, una línea recorre cada palabra y cada una de sus posiciones. Con cada una arma una pareja: posición, palabra. Y la última línea ordena las parejas por posición y une las palabras con espacios. Resultado: el resumen completo, como una frase normal.

### 4.4 Convertir una obra

[PANTALLA: líneas 27 a 43; a un lado, un JSON largo que se reduce a un diccionario pequeño]

La respuesta de OpenAlex trae mucha información. La función convertir se queda solo con lo que usa NexuZ.

Toma la ubicación principal, y de ahí la revista. Cuando algo puede faltar, usamos «o un diccionario vacío», para que no haya errores. Limpia el DOI, que es como el número de identidad de un artículo. Le quita el prefijo y lo pasa a minúsculas, para que un mismo DOI se vea siempre igual.

Después armamos el registro: el identificador, el DOI, el título, los primeros diez autores, el año, la revista, el idioma. El enlace es la página del artículo; si no hay, el DOI; y si tampoco, el identificador de OpenAlex, para que siempre haya algo que abrir. El resumen lo reconstruimos con la función de antes. Y la posición: uno es el primero que dio OpenAlex.

### 4.5 La función buscar

[PANTALLA: líneas 46 a 72, por tramos]

Y llegamos a buscar. Recibe la consulta y cuántos artículos queremos.

Primero, la caché. Mezclamos consulta y número en un texto, y sacamos su huella. Dos búsquedas iguales dan la misma huella, y por eso el mismo nombre de archivo. Si ese archivo existe, lo leemos y regresamos los registros. No volvemos a preguntar.

Si no existe, empezamos con una lista vacía. Luego repetimos los mismos pasos una vez por página, con lo que se llama un ciclo, porque el código pide las páginas de cien en cien. Armamos los parámetros: la consulta, el filtro «que tenga resumen», cuántos por página, el número de página y los campos. Si hay clave, la agregamos.

[PANTALLA: línea 59 resaltada; luego el código 200 y el 429]

Y esta es la línea importante: httpx.get. Aquí sale la pregunta real a OpenAlex, con un máximo de treinta segundos de espera. Después revisamos el código de respuesta, un número con el que el servidor nos dice cómo le fue. Doscientos significa «todo bien». Si es otro, detenemos el programa y avisamos. Si es el 429, lo más probable es que se acabó el saldo del día.

Si todo salió bien, pasamos el JSON a datos de Python y tomamos la lista de resultados. Convertimos cada obra y las sumamos a nuestra lista. Si llegaron menos de cien, ya no hay más páginas y salimos del ciclo.

Por último, creamos la carpeta de caché si no existe, guardamos la consulta, la fecha y los registros en un archivo, y devolvemos la lista.

### 4.6 La versión de la app

[PANTALLA: v3/fuentes/openalex.py, líneas 1 a 7]

Ahora el segundo archivo. Fíjate que no copiamos nada: importa CLAVE, URL y reconstruir_resumen del primero. Reutilizar es parte de escribir código corto.

Define CAMPOS con dos extras: el tipo de obra y si es de acceso abierto. Y TIPOS, un diccionario que traduce lo que elige la persona, «artículo», a lo que entiende OpenAlex: article, barra vertical, review. La barra vertical significa «o».

[PANTALLA: líneas 10 a 26; el filtro «has_abstract:true,type:article|review» creciendo pieza por pieza]

La función armar_filtro construye el texto del filtro pieza por pieza. Empieza con «que tenga resumen», salvo en libros, porque muchos no lo traen. Luego, cada «if» agrega una pieza solo si la persona la pidió: año inicial, año final, idioma, país, acceso abierto, tipo. Al final, une todo con comas.

[PANTALLA: líneas 29 a 50]

Su convertir es casi igual, con tipo, acceso abierto y la procedencia. Y buscar prepara los parámetros y llama a una función llamada pedir, que hace la petición pero con caché, y regresa la lista limpia.

## 5. Pruébalo tú

[PANTALLA: terminal; se escribe .venv\Scripts\python.exe produccion\tutorial\ep03\demo.py y aparece la salida]

Vamos a correrlo. Abrimos la terminal, que es la ventana donde se escriben comandos, y desde la carpeta de NexuZ escribimos este. Tranquila, tranquilo: no puedes romper nada. Este demo usa solo la caché de la consulta de geotermia, así que no gasta saldo.

Mira. Primero, la dirección de OpenAlex. Luego, el ejemplo pequeño: las palabras llegan desordenadas y salen como «La tierra enfría el aire». Después, cómo se arma el filtro. Y al final, los cien artículos: el primero se llama «Design of earth–air heat exchanger system», del año 2015, en la revista Geothermal Energy. Y los cien traen su resumen reconstruido.

## 6. Resumen

[PANTALLA: viñetas, una por una]

Repasemos. Una petición web es preguntarle algo a un servidor, y httpx lo hace desde Python. Los parámetros dicen qué buscamos y los filtros limitan los resultados. La respuesta viene en JSON. El resumen llega como índice invertido, y reconstruir_resumen lo acomoda. Convertir deja solo lo que usa NexuZ, y la caché evita repetir búsquedas.

## 7. Ejercicio

[PANTALLA: consola de Python con reconstruir_resumen({"mundo": [1], "Hola": [0]})]

Te dejo uno sencillo. Abre Python en la carpeta de NexuZ, importa reconstruir_resumen y pásale un índice con dos palabras desordenadas. ¿Qué crees que regresará? Después arma una frase tuya de cinco palabras. La pista: la posición cero es la primera palabra.

## 8. Cierre

[PANTALLA: tarjeta final con el enlace al código en GitHub y «Siguiente: episodio 04»]

Eso fue todo por hoy, y lo hiciste muy bien. Hicimos nuestra primera búsqueda y entendimos cada línea. Si algo no quedó claro, vuelve a ver el tramo que quieras; el código no se va a ir. El código está enlazado en la descripción. En el siguiente episodio veremos con más detalle la caché y las demás fuentes. Gracias por acompañarme, y nos vemos pronto.

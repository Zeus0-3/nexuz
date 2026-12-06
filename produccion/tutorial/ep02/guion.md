# Guion del episodio 02: «Conseguir las APIs: OpenAlex y Ollama»

Voz cálida, primera persona, ritmo tranquilo. Duración estimada: 10 a 12 minutos (unas 1,500 palabras habladas más las pausas de pantalla). Las marcas [PANTALLA: …] son para la edición; no se leen. Nunca se muestra una clave real: cuando salga el `.env`, se tapa con una franja o se usa una clave de mentira.

---

## 0. Cortinilla

[PANTALLA: cortinilla de terminal. Fondo oscuro, el cursor parpadea y se escribe letra por letra: `$ nexuz episodio 02 --apis`. Luego aparece el título «Conseguir las APIs: OpenAlex y Ollama».]

## 1. Bienvenida (aprox. 1 min)

Hola, qué gusto que sigas aquí. Soy Zeus. En el episodio anterior dejamos tu computadora lista: Python, la terminal, VS Code, el entorno virtual y pip. Si algo de eso te quedó a medias, pausa el video, regresa al episodio uno y vuelve; yo te espero.

[PANTALLA: título del episodio 01 en pequeño, que se desliza hacia un lado; entra una lista con dos íconos: «OpenAlex» y «Ollama».]

Hoy vamos a conseguir las dos puertas que NexuZ necesita para trabajar. Una sirve para traer artículos científicos, y se llama OpenAlex. La otra sirve para hacerle una pregunta a una inteligencia artificial sin salir de tu compu, y se llama Ollama. No necesitas saber programar. Te voy a explicar cada palabra nueva la primera vez que aparezca. Y si algo se te escapa, no pasa nada: puedes pausar y repetir las veces que quieras.

## 2. ¿Qué es una API? (aprox. 2 min)

Empecemos por la palabra rara: API. Imagina que estás en un restaurante. Tú estás en la mesa; la cocina está al fondo y no puedes entrar a cocinar. Entonces hay un mesero. Tú le dices qué quieres con las palabras del menú, él se lo lleva a la cocina y te trae el plato.

[PANTALLA: animación sencilla: persona en la mesa, mesero, cocina. Etiquetas: «tú = tu programa», «mesero = API», «cocina = el otro programa».]

Una API es ese mesero, pero entre dos programas. Un programa pide algo siguiendo reglas claras, y el otro responde. Las siglas vienen del inglés y quieren decir «interfaz de programación de aplicaciones». Pero quédate con el mesero.

Ahora, una clave de API es como tu número de cliente. Le dice a la cocina quién está pidiendo. Es una cadena larga de letras y números. Es solo tuya, y no se comparte. Piensa en una contraseña. Más adelante vemos por qué.

[PANTALLA: texto «clave de API = número de cliente. Es tuya. No se comparte.»]

## 3. ¿Para qué lo usamos en NexuZ? (aprox. 1.5 min)

Recuerda el flujo de NexuZ. Haces una pregunta. Buscamos artículos, los limpiamos y los agrupamos. Y te acercamos los que se parecen a lo que buscas. Recuerda también la idea central: NexuZ filtra y acerca, no juzga. Nunca dice que un artículo es bueno o malo.

[PANTALLA: diagrama del flujo con dos puntos resaltados: «Búsqueda en OpenAlex» y «Pregunta de enfoque con Ollama».]

En este episodio preparamos dos puntos de ese flujo. El primero es la búsqueda: NexuZ le manda tu pregunta a OpenAlex y recibe unos cien artículos. OpenAlex es un catálogo gratuito y abierto de publicaciones científicas. Mide cuánto lo usas con un saldo diario, como una tarjeta que se recarga cada mañana. Según su documentación, con clave tienes un dólar de uso al día, y sin clave solo diez centavos. No te cobran nada: es solo un límite para que nadie abuse. La clave te da más margen.

El segundo es la pregunta de enfoque. NexuZ hace una sola llamada a un modelo de lenguaje que corre en tu computadora. Un modelo de lenguaje, o LLM, es un programa que aprendió a escribir texto leyendo muchísimo texto. Piensa en un asistente que ya leyó una biblioteca entera. Y «local» quiere decir que vive en tu máquina. Tus datos no salen de ahí y no pagas por pregunta. Si algo falla, NexuZ tiene un respaldo que no usa LLM y sigue funcionando.

## 4. Paso a paso: tu clave de OpenAlex (aprox. 2 min)

Vamos a sacar tu clave. Es gratis.

[PANTALLA: navegador. Se escribe la dirección `openalex.org/settings/api`. Mostrar la página; si pide cuenta, mostrar crearla. TAPAR la clave con una franja o usar una de mentira.]

Abre tu navegador y entra a openalex punto org, diagonal, settings, diagonal, api. Si te pide crear una cuenta, créala, es gratuita. Ahí vas a ver tu clave. Cópiala. Y ojo, aquí viene la regla de oro: no la pegues en un chat, ni en un correo, ni en una captura de pantalla. Es como la contraseña de tu banco, pero con menos drama.

Ahora en la carpeta de NexuZ vamos a crear tu archivo de claves. Copiamos el archivo que se llama `.env.example` y a la copia le ponemos `.env`. Fíjate que empieza con un punto; así se llaman muchos archivos de configuración, no es error.

[PANTALLA: terminal de VS Code. Se escribe `Copy-Item .env.example .env`. En el explorador de archivos aparece `.env`.]

Lo abrimos en VS Code. Ves esta línea: OPENALEX, guion bajo, API, guion bajo, KEY, igual. Pega tu clave justo después del igual. Sin espacios y sin comillas. Guarda con Control S, y listo.

[PANTALLA: `.env` abierto, la línea `OPENALEX_API_KEY=` con el valor cubierto por una franja.]

## 5. El código, línea por línea (aprox. 3 min)

Hoy los archivos no tienen instrucciones de Python. Son configuración, o sea ajustes que le dicen a la app cómo portarse. Aun así, vale la pena leerlos línea por línea. Tranquilo: no hay que memorizar nada.

[PANTALLA: `.env.example` completo en VS Code. Resaltar cada tramo según se nombra.]

Este es `.env.example`, la plantilla. Es la que sí se comparte, porque está vacía. Las líneas que empiezan con una almohadilla, el símbolo de gato, son comentarios: notas para humanos que la computadora ignora. Las dos primeras te dicen: copia este archivo como `.env` y pon tu clave gratuita. Y que sin clave la app funciona, pero comparte un saldo pequeño con toda tu red.

La tercera es la importante: `OPENALEX_API_KEY` igual. Es lo que se llama una variable de entorno. Suena difícil, pero es solo una etiqueta con un dato adentro: un nombre, un igual, y un valor. Aquí el valor está vacío a propósito. En tu `.env` va tu clave.

[PANTALLA: resaltar líneas 5 a 14, luego atenuarlas.]

Más abajo hay unas fuentes de pago: ScienceDirect, Springer, IEEE y Web of Science. Fíjate que todas tienen un gato adelante. Eso las deja comentadas, es decir, apagadas. Solo si tu institución te da una clave, quitas el gato y la pegas. Y ojo con los términos de cada una: usa solo tu clave propia.

[PANTALLA: resaltar líneas 16 a 21.]

Después vienen dos fuentes gratuitas opcionales. Semantic Scholar funciona sin clave, y Unpaywall pide tu correo, no una clave, y solo se usa si tú lo pones. NexuZ nunca manda un dato personal sin tu permiso.

[PANTALLA: abrir `.gitignore`. Resaltar las líneas 1 a 4.]

Ahora el candado. Este es `.gitignore`. Git es el programa que guarda el historial de tu proyecto, como un cuaderno donde se anota cada cambio. GitHub es la página de internet donde ese proyecto se publica. Este archivo es una lista de cosas que Git debe ignorar, es decir, que nunca suba. Mira la primera: `.venv` con diagonal, tu caja de herramientas del episodio uno. Pesa mucho, y cada quien puede volver a crearla.

[PANTALLA: resaltar la línea 2, `.env`, con un recuadro grande; aparece el texto «Aquí se protege tu clave».]

Y la segunda, la más importante de todo el episodio: `.env`. Gracias a esta línea, aunque le pidas a Git que suba todo, tu `.env` no entra. Si se subiera, cualquiera podría usar tu clave y gastar tu saldo. En cambio `.env.example`, que está vacío, sí se sube.

[PANTALLA: resaltar líneas 3 a 12.]

Las siguientes líneas ignoran archivos automáticos o pesados. Por ejemplo, las copias que guarda Python, la caché de OpenAlex, tus sesiones de uso y el clasificador entrenado. La caché es una copia guardada en tu compu para no pedir lo mismo dos veces. Y el clasificador es un programita que ya aprendió a separar artículos. Fíjate en el signo de admiración: significa «esta sí». Aquí se conserva la carpeta de evaluación, porque sí queremos publicarla.

[PANTALLA: resaltar líneas 13 a 24.]

Y al final, la producción pesada: videos y audios, que se pueden volver a generar. También las carpetas de salida de Quarto, el programa con el que armamos este libro. Con eso tienes el candado completo.

## 6. Paso a paso: Ollama y el modelo (aprox. 1.5 min)

Ahora la segunda puerta. Entra a ollama punto com, diagonal, download, y baja el instalador para tu sistema. El instalador es el archivo que pone el programa en tu computadora. Ábrelo y sigue las pantallas.

[PANTALLA: navegador en `ollama.com/download`. Después, instalador (acelerar).]

Cuando termine, abre una terminal. Es esa ventana de texto donde le escribes órdenes a la compu. Escribe: `ollama pull qwen3.5:9b`. «Pull» quiere decir «jalar»: Ollama jala el modelo de internet y lo guarda en tu computadora. En la mía ocupa unos seis punto seis gigas, que es una medida de espacio en disco. Así que ten espacio y paciencia, porque puede tardar.

[PANTALLA: terminal con `ollama pull qwen3.5:9b`; la barra de progreso avanza (acelerar con corte).]

Para comprobar, escribe `ollama list`, que muestra los modelos que ya tienes. Si ves `qwen3.5:9b` en la lista, ya quedó. Ese nueve be significa unos nueve mil millones de parámetros. Son los números internos que el modelo aprendió.

## 7. Pruébalo tú (aprox. 1 min)

Ahora la prueba. Desde la raíz del proyecto, que es la carpeta principal de NexuZ, corre mi demo. Un demo es un programita de muestra. Lo corres con el Python del entorno virtual.

[PANTALLA: terminal con `.venv\Scripts\python.exe produccion\tutorial\ep02\demo.py`. Mostrar la salida del archivo `salida.txt`.]

Fíjate en tres cosas. Primero, dice si existe tu `.env` y si tiene una clave, pero nunca la imprime. Segundo, confirma que `.env` está en `.gitignore`. Si ves True, quiere decir que sí. Tercero, lee una búsqueda de OpenAlex desde la caché, o sea, sin gastar saldo, y ve qué modelos tiene Ollama. En mi computadora aparece `qwen3.5:9b`. Si a ti Ollama no te responde, el demo lo dice sin romperse, igual que NexuZ. Y si todo salió bien, felicidades: ya tienes las dos puertas abiertas.

## 8. Resumen y ejercicio (aprox. 1 min)

Resumamos. Una API es el mesero entre dos programas, y la clave es tu número de cliente. OpenAlex nos da artículos; con clave tienes más saldo. La clave vive en `.env`, nunca en el código, y `.gitignore` evita que se suba. Y Ollama corre el modelo en tu computadora; usamos `qwen3.5:9b`.

[PANTALLA: lista con cinco viñetas que aparecen una a una.]

Tu ejercicio: abre `.gitignore` y encuentra la línea que protege tu clave. Luego escribe `ollama list` y anota el nombre y el tamaño de tu modelo. La pista: la línea que buscas es la segunda del archivo.

## 9. Cierre

En el siguiente episodio vamos a usar esa clave de verdad: vamos a hacer nuestra primera búsqueda en OpenAlex con Python. Si te sirvió, compártelo con alguien que quiera empezar. Nos vemos pronto.

[PANTALLA: texto «Episodio 03: OpenAlex con Python». Fundido a negro. Créditos: código GPL-3.0, contenidos CC BY-SA 4.0, © 2026 Zeus Neory López Flores.]

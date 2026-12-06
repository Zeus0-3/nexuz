# Guion ep. 00: Bienvenida, qué vamos a construir

Duración estimada: 8 a 9 minutos. Tono cálido, primera persona.

## Apertura
[PANTALLA: cortinilla de terminal con el texto `$ nexuz episodio 00 --bienvenida`]

Hola, soy Zeus. Bienvenida, bienvenido. Si llegaste hasta aquí sin haber programado nunca, quiero decirte algo desde el principio: vas a estar acompañado en cada paso. Aquí nadie nace sabiendo, y yo tampoco.

En los videos anteriores te conté por qué existe NexuZ: mis revisiones bibliográficas se me hacían cada vez más largas, y quise una herramienta que me ayudara a ordenarlas. Hoy empieza lo práctico. Pero en este episodio todavía no vamos a escribir código. Primero quiero que veas hacia dónde vamos, como cuando miras el mapa antes de salir de viaje.

## ¿Qué es NexuZ?
[PANTALLA: captura de pruebas/salida/01_inicio.png, pantalla de inicio]

NexuZ es una app, o sea, un programa que usas en tu computadora, como tu calculadora o tu reproductor de música. Convierte una pregunta vaga en un mapa de estudio y en una lista de lectura corta.

Y quiero que te quedes con una frase: NexuZ filtra y acerca, no juzga. No te dice si un artículo es bueno o malo. Te ayuda a llegar más rápido a los que se parecen a lo que buscas.

## ¿Con qué se construye?
[PANTALLA: dibujo simple de un restaurante: cocina atrás, comedor adelante, ventanilla en medio]

Se construye con dos mundos. Por detrás, Python. Python es un lenguaje de programación: una forma de darle instrucciones a la computadora con palabras casi normales. Piénsalo como una receta de cocina: una lista de pasos que se hacen en orden.

Por delante, lo que ves en el navegador: HTML, CSS y JavaScript. HTML pone el contenido. CSS lo viste, con colores y letras. Y JavaScript lo hace reaccionar cuando haces clic.

La analogía que me gusta es la de un restaurante. La cocina es Python: ahí se prepara todo. El comedor es la página web: es lo que ve quien llega. Y entre los dos hay una ventanilla, por donde se pasan los platos. Esa ventanilla es un servidor: un programa pequeño que atiende los pedidos del navegador. Vive solo en tu computadora, no sale a internet.

## El recorrido de la app
[PANTALLA: capturas en orden: 02_pregunta.png, 04_enfoque.png, 05_ronda1.png, 06_resultado.png, 07_exportado.png]

Vamos a recorrerla. Escribes una pregunta. NexuZ busca unos cien artículos en OpenAlex, que es un catálogo abierto y gratuito de publicaciones científicas.

Luego limpia el texto y lo convierte en números. La computadora no entiende palabras, pero sí números. Esa técnica se llama TF-IDF. Después agrupa los artículos parecidos con otra técnica, K-means. No te preocupes por los nombres: les dedicamos un episodio a cada una.

Después, le pregunta una sola vez a un modelo de lenguaje. Es un programa de inteligencia artificial que corre en tu propia computadora, y escribe una pregunta de enfoque para ti. Si no lo tienes instalado, hay un respaldo que funciona sin él.

Entonces vienen las tarjetas, en tres rondas. Tú dejas las que te sirven y tiras las que no, y NexuZ aprende de eso.

Al final arma un grafo de conceptos, que es un dibujo de puntos unidos por líneas para ver cómo se relacionan las ideas. También arma una lista de lectura corta. Y lo exporta todo a archivos que puedes abrir en tus programas de referencias, esos donde guardas los artículos que lees.

[PANTALLA: demo web de la app, el recorrido con las sesiones precalculadas, aceleradas]

## El mapa del curso
[PANTALLA: tabla del mapa del curso, resaltando cada parte conforme se nombra]

El curso tiene cinco partes. La primera es preparación: herramientas y APIs. Una API es una puerta por la que un programa le pide datos a otro. La segunda, datos: buscar en OpenAlex y guardar una copia para no pedir dos veces lo mismo. La tercera es la inteligencia: TF-IDF, K-means, el modelo de lenguaje, el aprendizaje con tus tarjetas, el grafo y la lista. La cuarta, la interfaz: el servidor, HTML, CSS y JavaScript. Y la quinta, el cierre: exportar, evaluar y publicar.

## Cómo seguir el curso
[PANTALLA: el libro abierto en el navegador junto al video]

Cada episodio tiene un capítulo en el libro y un video corto como este. Mi recomendación: lee el capítulo, mira el video, y corre el ejemplo de la sección «Pruébalo tú». No te saltes pasos, porque cada uno se apoya en el anterior. Y si algo no te sale, es normal. Vuelve a leer, prueba otra vez. Así aprendí yo.

## El código, línea por línea
[PANTALLA: archivo NexuZ.bat, resaltando cada línea con su anotación]

Hoy solo hay un archivo, y es chiquito: NexuZ.bat. Es una lista corta de órdenes para Windows. Tiene cinco líneas, y con un doble clic enciende toda la app.

La primera, arroba echo off, le dice a Windows que no escriba cada comando en pantalla, para que la ventana quede limpia.

La segunda se mueve a la carpeta donde está el archivo, para que el programa encuentre sus cosas sin importar desde dónde lo abriste.

La tercera activa el entorno virtual. Es como una cajita con las herramientas de Python que NexuZ necesita, para no mezclarlas con las de otros proyectos.

La cuarta es la importante: le pide a Python que corra el servidor, la ventanilla del restaurante. Con eso la app queda disponible en tu navegador, en una dirección que es solo de tu computadora: 127.0.0.1, puerto 8000. El puerto es como el número de ventanilla. Y solo tú puedes verla.

Y la quinta, pause, deja la ventana esperando, para que si algo falla alcances a leer el mensaje.

## Pruébalo tú
[PANTALLA: terminal corriendo `.venv\Scripts\python.exe produccion\tutorial\ep00\demo.py` y mostrando la salida real]

Ahora te toca. Abre la terminal, que es la ventana donde se escriben órdenes. Párate en la carpeta del proyecto y corre el demo que dejé en el libro. Un demo es un programa corto de demostración. Usa una copia guardada de la búsqueda de geotermia, así que no necesitas internet.

Vas a ver los cien artículos, la tabla de números, los cinco grupos que encontró K-means y la pregunta de enfoque. Esos son los primeros pasos del flujo. Los nombres de los grupos se ven raros porque cada uno se nombra con sus palabras más características, y están en inglés porque los artículos están en inglés. Más adelante vamos a ver de dónde salen.

## Resumen y ejercicio
[PANTALLA: lista de viñetas del resumen]

Repasemos. NexuZ convierte una pregunta vaga en un mapa de estudio. Filtra y acerca, no juzga. Python trabaja por detrás, el navegador por delante. Y NexuZ.bat lo enciende todo con doble clic.

Tu ejercicio es sencillo: abre NexuZ.bat con el Bloc de notas, cuenta sus líneas y encuentra la que enciende el servidor. No cambies nada, solo mira. Si te trabas, la pista: es la que empieza con python.

## Cierre
[PANTALLA: portada del siguiente episodio]

Eso es todo por hoy. En el siguiente episodio preparamos las herramientas para empezar a construir. Gracias por acompañarme, y nos vemos ahí.

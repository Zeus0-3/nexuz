# Guion — Episodio 01: Herramientas: Python, la terminal, VS Code, venv y pip

Duración estimada: 10–11 minutos (unas 1,500 palabras a ritmo tranquilo). Voz cálida, primera persona.

## Apertura

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 01 --herramientas»]

Hola, ¿cómo estás? Qué gusto tenerte aquí. Soy Zeus y en el episodio anterior te conté de dónde nace NexuZ y qué vamos a construir juntos: una app que convierte una pregunta vaga en un mapa de estudio.

Hoy hacemos algo menos vistoso, pero que lo sostiene todo: dejar tu computadora lista. Y te lo prometo: si nunca has programado, no pasa nada. Vamos a ir despacio. Cada palabra rara te la explico la primera vez que aparece. Y si algo se te pasa, puedes pausar el video y volver.

[PANTALLA: título «Herramientas: Python, la terminal, VS Code, venv y pip», cinco íconos en fila]

Hoy vemos cinco cosas: Python, la terminal, VS Code, el entorno virtual y pip. Y al final miramos dos archivos muy cortos de NexuZ: requirements.txt y NexuZ.bat.

## ¿Qué es Python?

[PANTALLA: una receta de cocina junto a unas líneas de código]

Empecemos por lo básico. Un lenguaje de programación es una forma de escribir instrucciones, en texto y con reglas muy claras, para que la computadora las ejecute. Piénsalo como una receta de cocina. La computadora es una cocinera muy obediente: hace exactamente lo que dice la receta, ni más ni menos. Si la receta dice «sal», pone sal; no adivina que querías pimienta.

Python es uno de esos lenguajes. Lo elegí por dos razones. Una: se lee casi como un inglés sencillo. Dos: tiene muchísimas bibliotecas. Una biblioteca es código que otras personas ya escribieron y compartieron. Es como pedir prestado un recetario en vez de inventar cada platillo desde cero.

## La terminal

[PANTALLA: abrir PowerShell, escribir `python --version`, mostrar la respuesta]

Segunda herramienta: la terminal. En Windows se llama PowerShell. Es una ventana donde, en lugar de hacer clic en botones, escribes órdenes. A cada orden escrita se le llama comando. Al principio se siente rara, como hablar con alguien que solo entiende frases exactas. Pero después de un rato te das cuenta de que es muy rápida. Para abrirla, presionas la tecla de Windows, escribes PowerShell y das Enter.

Mira, escribo python, espacio, dos guiones, version, y Enter. Y la computadora me contesta qué versión de Python tiene. Eso es todo: tú escribes una orden, ella responde.

## VS Code

[PANTALLA: VS Code abierto con la carpeta de NexuZ; resaltar la terminal integrada]

Antes de seguir, una nota: si todavía no tienes Python ni VS Code, los descargas de python.org y de code.visualstudio.com, y los instalas como cualquier programa. Solo un detalle importante: cuando instales Python, marca la casilla que dice «Add python.exe to PATH». Así la terminal sabrá dónde encontrarlo. Los enlaces están en la descripción.

Tercera: VS Code, que significa Visual Studio Code. Es un editor de texto hecho para código. Colorea las palabras para que puedas leer mejor, te avisa cuando algo está mal escrito y trae una terminal integrada, así que no tienes que cambiar de ventana.

Si la terminal es hablar con la computadora, VS Code es la libreta donde escribes la receta.

## El entorno virtual, .venv

[PANTALLA: animación de una caja de herramientas por proyecto]

Cuarta: el entorno virtual. Imagina que cada proyecto tiene su propia caja de herramientas. En la caja de NexuZ meto las bibliotecas que NexuZ necesita; en la caja de otro proyecto, las suyas. Así no se mezclan ni se estorban.

Técnicamente, un entorno virtual es una carpeta con su propia copia de Python y sus propias bibliotecas. Por costumbre se llama punto venv. Viene de «virtual environment», que en inglés quiere decir entorno virtual.

Se crea con un comando: python, espacio, guion m, venv, espacio, punto venv. Y se activa con otro: punto venv, barra, Scripts, barra, activate. Cuando funciona, aparece entre paréntesis venv al inicio del renglón de la terminal. Esa es tu señal de que estás dentro de la caja.

Si Windows te dice que la ejecución de scripts está deshabilitada, no te asustes: es una protección. En el libro te dejo el comando para quitarla.

[PANTALLA: terminal con «(.venv)» resaltado al inicio del renglón]

## pip

Quinta: pip. Es el instalador de bibliotecas de Python. Le dices el nombre de una biblioteca y la descarga e instala en tu caja. Si quieres una sola, escribes pip install y el nombre. Pero si quieres muchas a la vez, usas una lista. Esa lista es justo nuestro primer archivo.

## ¿Para qué lo usamos en NexuZ?

[PANTALLA: diagrama del flujo de NexuZ con el «paso 0» resaltado]

¿En qué parte del flujo entra todo esto? Es el paso cero. Antes de buscar en OpenAlex, antes de limpiar el texto, antes de agrupar con K-means, necesitamos Python y las bibliotecas instaladas. No te preocupes por esos nombres: los vemos en los próximos episodios. Por ahora, OpenAlex es un catálogo abierto de artículos científicos; TF-IDF convierte texto en números; y K-means agrupa los artículos que se parecen.

Y recuerda la idea central de NexuZ: filtra y acerca, no juzga. Estas herramientas no cambian eso; solo hacen posible que corra en tu compu.

## El código, línea por línea

[PANTALLA: requirements.txt completo, luego recorrido línea por línea con la explicación]

Vamos al primer archivo: requirements.txt. Es una lista de compras: una biblioteca por renglón. No hace falta que memorices ninguna; solo quiero que veas para qué sirve cada una.

Numpy trabaja con números en bloques, que se llaman arreglos. De ahí salen las matrices de TF-IDF, que son tablas de números, y las distancias entre artículos.

Scipy son matemáticas científicas. Nosotros no la usamos directamente; la necesita scikit-learn por dentro.

Pandas maneja tablas, con filas y columnas. Los pasos de NexuZ lo usan para sus tablas de métricas y resultados.

Scikit-learn es la de aprendizaje automático. Aquí viven el TF-IDF y el K-means. Un detalle curioso: se instala como scikit-learn, pero en el código se escribe sklearn.

Nltk sirve para trabajar con texto. La usamos para la lista de palabras vacías, esas como «de», «la» o «the», que se descartan antes del TF-IDF.

Httpx hace peticiones por internet: pide información a otra computadora y recibe la respuesta. Con ella NexuZ le pregunta a OpenAlex por los artículos.

Python-dotenv lee un archivo llamado punto env, donde van las claves, que son como contraseñas de servicios, para que nunca queden escritas dentro del código.

Matplotlib dibuja gráficas. En los pasos del curso, con ella sale la imagen del mapa en dos dimensiones.

Joblib guarda objetos de Python en disco y los vuelve a cargar, por ejemplo el clasificador ya entrenado, para no repetir el entrenamiento.

Y ollama es la biblioteca para hablar con Ollama, el programa que corre el modelo de lenguaje en tu computadora. Un modelo de lenguaje es la inteligencia artificial detrás de los chats que quizá ya conoces. NexuZ le hace una sola llamada por sesión.

[PANTALLA: NexuZ.bat completo, luego recorrido línea por línea]

El segundo archivo es NexuZ.bat. Es un archivo por lotes de Windows: una lista de comandos que se ejecutan en orden cuando le das doble clic. Es el botón de encendido de la app.

Primera línea: arroba echo off. Apaga el eco; Windows deja de imprimir cada comando antes de ejecutarlo, y la ventana se ve limpia.

Segunda: cd, espacio, barra d, y entre comillas un porcentaje, tilde, d, p, cero. No tienes que aprenderte eso de memoria. Cd cambia de carpeta, y lo demás significa «la carpeta donde vive este archivo». Así funciona sin importar desde dónde lo abras.

Tercera: call, y la ruta a activate. Activa el entorno virtual, la caja de herramientas.

Cuarta: python, guion m, v3 punto servidor. Arranca el servidor local de NexuZ. Un servidor es un programa que se queda encendido esperando peticiones; aquí, tu navegador le pide la página a tu propia computadora. Cuando corre, la app queda en la dirección 127.0.0.1, dos puntos, 8000. Esa dirección quiere decir «esta misma computadora».

Y quinta: pause. Espera a que presiones una tecla antes de cerrar, para que alcances a leer cualquier error.

## Pruébalo tú

[PANTALLA: terminal corriendo `.venv\Scripts\python.exe produccion\tutorial\ep01\demo.py`; mostrar la salida de salida.txt]

Ahora te toca. Desde la carpeta principal del proyecto, con el Python del punto venv, corre mi pequeño demo. Verifica dos cosas: que estás dentro del entorno virtual y que cada biblioteca de la lista está instalada.

Mira lo que salió en mi compu: mi versión de Python, la ruta del ejecutable dentro de punto venv, un True que confirma que estoy en el entorno, y las diez bibliotecas con su versión y para qué las usa NexuZ. Las versiones en la tuya pueden ser distintas, y está bien.

## Resumen

[PANTALLA: viñetas del resumen, una por una]

Repasemos. Un lenguaje de programación es una forma de dar instrucciones a la computadora, y Python es el nuestro. La terminal recibe órdenes escritas y VS Code es el editor donde escribes. El entorno virtual aísla las bibliotecas de cada proyecto y pip las instala. El archivo requirements.txt lista las diez bibliotecas de NexuZ, y NexuZ.bat activa el entorno y arranca el servidor con doble clic.

## Ejercicio

[PANTALLA: texto del ejercicio]

Te dejo un ejercicio sencillo. Abre una terminal en la carpeta de NexuZ, activa el entorno virtual y escribe pip list. Busca las diez bibliotecas de la lista y anota la versión de tres de ellas. Si no ves el venv entre paréntesis, te falta activarlo.

## Cierre

[PANTALLA: pantalla final con el enlace al libro y a GitHub, «Siguiente: episodio 02»]

El libro con todo el texto y el código está en la descripción, junto con el enlace al repositorio. Si algo no te salió, no te preocupes: es lo más normal del mundo. Escríbelo en los comentarios y lo resolvemos.

Gracias por acompañarme. En el siguiente episodio hablamos de las APIs. Nos vemos.

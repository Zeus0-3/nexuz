# Guion del episodio 15: Frontend III: JavaScript, la página que conversa

Duración estimada: 10 a 12 minutos leído con calma. Voz cálida, primera persona.

## 1. Apertura

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 15 --javascript»]

Hola, soy Zeus, y bienvenido, bienvenida, al episodio quince de «NexuZ desde cero». En el episodio trece armamos el esqueleto de la página con HTML, y en el catorce le dimos aspecto con CSS. Pero hasta ahora es como una fotografía bonita: le das clic y no pasa nada. Hoy le damos voz. Hoy hablamos de JavaScript.

[PANTALLA: la página de NexuZ en modo demo, un clic en una sesión del historial]

No necesitas haber programado nunca. Vamos a ir juntos, bloque por bloque, y yo te explico cada pieza. Si algo no te queda claro, no pasa nada: pausa el video y vuelve a escucharlo.

## 2. ¿Qué es JavaScript?

[PANTALLA: diagrama de restaurante: cocina = Python, carta y mesas = HTML y CSS, mesero = JavaScript]

JavaScript es un lenguaje de programación, o sea, una forma de darle instrucciones a la computadora. Vive dentro de tu navegador, el programa con el que ves páginas web. Para entenderlo, piensa en un restaurante. La cocina es Python: ahí se busca, se calcula, se agrupa. A esa cocina le decimos servidor: es el programa que recibe pedidos y devuelve respuestas. La carta y las mesas son HTML y CSS. Y JavaScript es el mesero: toma tu pedido, lo lleva a la cocina, espera, y te trae el plato a la mesa. El mesero no cocina nada. Por eso la primera línea del archivo dice: «Python hace todo el cálculo; aquí solo se pinta y se pregunta».

[PANTALLA: cuatro tarjetas: variable, función, async/await y fetch, evento]

Antes de empezar, cuatro palabras que vamos a oír mucho. Una variable es una cajita con nombre donde guardas un dato. Una función es una receta con nombre: la escribes una vez y la llamas cuando la necesitas.

Fetch es un pedido al servidor. Como la respuesta tarda, escribimos await, que significa «espera aquí». Lo ponemos dentro de una función marcada como async. Así la página no se congela mientras espera.

Y un evento es algo que ocurre, como pulsar una tecla o hacer clic. En el libro hay tres palabras más, lista, objeto y JSON, por si las necesitas.

## 3. ¿Para qué lo usamos en NexuZ?

[PANTALLA: el flujo completo de NexuZ resaltando todos los pasos]

JavaScript está en todos los pasos, pero siempre como mesero. Pinta cada pantalla, manda al servidor lo que decides, maneja las flechas del teclado en las tarjetas y dibuja el grafo de conceptos con una biblioteca llamada vis-network. Y tiene un truco: el modo demo. GitHub Pages no corre Python, así que la demo lee respuestas ya calculadas en lugar de preguntarle a un servidor.

Y recuerda nuestra frase: NexuZ filtra y acerca, no juzga. La página te ayuda a decidir a ti; no califica ningún artículo.

## 4. El código, línea por línea

[PANTALLA: web/app.js completo, luego recorrido por bloques con resaltado]

El archivo tiene doscientas diecinueve líneas. Lo recorremos en once bloques.

**Bloque 1, constantes y atajos.** [PANTALLA: líneas 1 a 9] Aquí guardamos lo que se usa en todo el archivo: los textos del menú de intenciones, seis colores, uno por grupo, y dos atajos. El primer atajo es el signo de dinero: sirve para encontrar un elemento de la página por su nombre. El segundo es «esc»: cambia los símbolos peligrosos por versiones seguras, para que un título raro no se confunda con código y rompa la página. Al final, las variables de memoria: en qué modo vas, qué sesión, qué tarjeta.

**Bloque 2, modo demo.** [PANTALLA: líneas 11 a 20] La constante DEMO vale verdadero si la dirección termina en github punto io. Y la función archivoDemo traduce «pregunta al servidor» por «abre este archivo ya calculado»: el historial, el enfoque, las tarjetas de cada ronda, el resultado.

**Bloque 3, la función pedir.** [PANTALLA: líneas 22 a 37] Esta es la más importante: es la única puerta hacia Python. Si estamos en demo, lee el archivo. Si no, hace un fetch al servidor, mandando el id de tu sesión y tus datos. Y si el servidor no responde, el catch, que significa «atrapar», agarra el fallo. Entonces la página te dice con claridad que abras NexuZ punto bat. Fíjate: si hay error, devuelve nulo, que quiere decir «nada». Así, quien llamó sabe que no debe seguir.

**Bloque 4, mostrar.** [PANTALLA: líneas 39 a 48] Enciende una pantalla y apaga las demás, sube la barra de progreso, y marca las etiquetas de arriba: la actual y las ya hechas. Una pantalla a la vez.

**Bloque 5, insignia e inicio.** [PANTALLA: líneas 50 a 62] La insignia dice si el artículo es de acceso abierto, verde, o de pago, morado; si no sabemos, no pinta nada: no inventamos. Y la función inicio muestra la portada y, con una herramienta llamada map, convierte cada sesión del historial en un recuadro con clic. Map toma una lista y transforma cada elemento: aquí, cada sesión se vuelve un recuadro.

**Bloque 6, elegir modo y buscar.** [PANTALLA: líneas 64 a 85] Elegir modo cambia el título y el menú según seas estudiante o científico. Buscar revisa que haya pregunta, junta lo que llenaste en un objeto, que es como una ficha con campos. Después copia siete campos con una sola línea y pide la búsqueda. Cuando responde, guarda el id de la sesión y pasa al paso dos.

**Bloque 7, enfoque.** [PANTALLA: líneas 87 a 108] Pide los grupos y la pregunta de enfoque. Luego pintar el enfoque dibuja una caja de color por opción y el mapa. En el mapa hay un punto por documento, y sus posiciones se ajustan de cero a cien para que todos quepan en el dibujo.

**Bloque 8, las tarjetas.** [PANTALLA: líneas 110 a 147] Aquí vive el juego de tirar, quedarte o saltar. Pintar tarjeta muestra una tarjeta a la vez. Mover guarda tu decisión, la anima y, trescientos cincuenta milisegundos después, muestra la siguiente. Deshacer quita la última decisión y retrocede. Terminar ronda manda tus decisiones al servidor.

**Bloque 9, teclas y arrastre.** [PANTALLA: líneas 149 a 161, mostrar las flechas del teclado] Un oyente es una instrucción que se queda escuchando el teclado. Cada vez que pulsas una flecha, reacciona: izquierda tira, derecha te lo quedas, arriba salta, abajo deshace. También puedes arrastrar la tarjeta: si el arrastre pasa de ochenta píxeles, cuenta.

**Bloque 10, el resultado.** [PANTALLA: líneas 163 a 208, mostrar el grafo animado] Pinta la lista de lectura y el grafo con vis-network. Los nodos son los círculos del grafo y los nexos son las líneas que los unen. La función los prepara, crea la red, y cuando la red se acomoda, ajusta la vista para que se vea completa. Si haces clic en un concepto, la función resaltar ilumina los artículos que lo mencionan. También están exportar y bajar el PNG del grafo.

**Bloque 11, pintar, abrir y arranque.** [PANTALLA: líneas 210 a 219] La función pintar mira en qué paso iba la sesión y llama a la función de dibujo correcta. Y la última línea, inicio de paréntesis, es la que pone todo a andar. Todo lo anterior solo declaraba recetas, es decir, las dejaba escritas. Esta línea es la que las pone a cocinar.

## 5. Pruébalo tú

[PANTALLA: terminal con el comando y la salida de salida.txt]

Este demo no ejecuta el JavaScript, eso lo hace el navegador. Lee el archivo como texto y te enseña sus funciones, las rutas que pide y las respuestas de la demo. Copia el comando de la página del libro, córrelo desde la raíz del proyecto, y compara tu salida con la mía.

## 6. Resumen y cierre

[PANTALLA: viñetas del resumen]

Repasemos. JavaScript es el mesero de la página. Pedir es la única puerta hacia Python. El modo demo cambia preguntas por archivos ya calculados. Mostrar enciende una pantalla y apaga las demás. Las flechas llaman a mover y deshacer. Y vis-network dibuja el grafo.

De tarea: cambia un color de la lista de colores y mira qué grupo cambia. Hay una pista en el libro.

[PANTALLA: enlace al repositorio y logotipo de NexuZ]

Con esto termina la parte de la interfaz. Gracias por acompañarme. Nos vemos en el siguiente episodio.

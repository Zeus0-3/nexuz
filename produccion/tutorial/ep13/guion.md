# Guion del episodio 13: Frontend I, HTML, el esqueleto de la página

Duración estimada: 10–12 minutos. Voz cálida, en primera persona, sin prisa.

## 0. Cortinilla

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 13 --html»]

## 1. Bienvenida

[PANTALLA: Zeus o logo de NexuZ, luego el diagrama del flujo con «backend» resaltado y «frontend» apareciendo al lado]

Hola, bienvenida, bienvenido. En el episodio anterior armamos el backend: el servidor que recibe tu pregunta, guarda las sesiones y corre todo el flujo. Pero un servidor sin cara no le sirve a nadie. Alguien tiene que ver los botones y escribir la pregunta.

Piensa en un restaurante. El backend es la cocina, donde se prepara todo. El frontend es el comedor: lo que el cliente ve y toca. Hoy empezamos con ese comedor, y lo primero que necesita es un esqueleto: un archivo de HTML. No necesitas haber programado nunca. Yo te voy a ir acompañando línea por línea, y si algo no queda claro a la primera, no pasa nada: pausa el video y vuelve a escucharlo.

## 2. ¿Qué es HTML?

[PANTALLA: título «¿Qué es HTML?»; animación de unos planos de casa]

HTML significa «lenguaje de marcas de hipertexto». Suena muy serio, pero la idea es sencilla. HTML no calcula nada y no toma decisiones. Solo marca qué es cada cosa: esto es un título, esto es un botón, esto es una lista.

Piensa en los planos de una casa. Los planos dicen dónde va la cocina, cuántos cuartos hay y dónde están las puertas. No dicen de qué color son las paredes, y tampoco hacen que se prenda el foco. El color lo pone el CSS, que veremos en el siguiente episodio, y lo que se mueve lo pone JavaScript, que vendrá después. HTML es solo el plano.

[PANTALLA: ejemplo corto «<h1>Hola</h1>» con las partes señaladas: etiqueta de apertura, contenido, etiqueta de cierre]

Antes, una palabra: el navegador es el programa con el que abres páginas, como Chrome o Edge. Un archivo HTML es el texto que el navegador lee para saber qué dibujar.

Ahora sí. Para leer el código necesitas cinco ideas. La primera es la etiqueta: una marca entre signos de menor y mayor, como h1. Casi siempre viene en pareja: se abre con h1 y se cierra con h1 con una diagonal. Lo que queda en medio es el contenido.

La segunda es el atributo: un dato extra dentro de la etiqueta de apertura, con la forma nombre igual a valor entre comillas.

La tercera es el id. Es un atributo especial, un nombre único para un elemento. Gracias a él, otros archivos pueden encontrar justo ese elemento. Quédate con esta idea, porque la vamos a ver muchísimo.

La cuarta es anidar: poner unas etiquetas dentro de otras, como cajas dentro de cajas. Por eso hay que cerrarlas en orden inverso: la última que abriste es la primera que cierras.

Y la quinta es la clase. Es otro atributo, pero a diferencia del id, varios elementos pueden compartirla. Es como una etiqueta de color en las carpetas: todas las que tienen el mismo color se tratan igual.

Una última cosa. Cuando oigas que algo «llama a una función», piensa en una receta con nombre: al hacer clic, el programa ejecuta esa receta. Cómo está escrita lo veremos más adelante.

## 3. ¿Para qué lo usamos en NexuZ?

[PANTALLA: las seis pantallas de la app una junto a la otra, con su nombre: inicio, pregunta, espera, enfoque, tarjetas, resultado]

En NexuZ, el archivo web index punto html define las seis pantallas de la app: inicio, pregunta, espera, enfoque, tarjetas y resultado. Cada pantalla es una etiqueta section. Y el JavaScript, que es el archivo que le da vida a la página, va a mostrar una a la vez, tal como lo dice un comentario que está en la línea 11 del archivo.

[PANTALLA: resaltar la pantalla de pregunta y su formulario]

Aquí es donde empieza todo: escribes tu pregunta, eliges tu nivel, el tipo de documento, los años, el idioma. Y acuérdate de la frase de NexuZ: filtra y acerca, no juzga. Estos filtros sirven para acercar los resultados a lo que buscas, no para calificarlos.

## 4. El código, línea por línea

[PANTALLA: se abre web/index.html en el editor; mostrar «111 líneas»]

El archivo tiene 111 líneas. Lo vamos a recorrer por zonas.

### 4.1 La cabecera

[PANTALLA: líneas 1 a 9 resaltadas; cada línea se ilumina cuando la menciono]

Arriba, la línea 1 dice «doctype html». Es una forma de decirle al navegador: este archivo es HTML moderno. La línea 2 abre la etiqueta html, que envuelve toda la página, y dice que el idioma es español.

La línea 3 abre head, la cabeza. Ahí va información que no se ve como contenido. La línea 4 dice que usamos UTF-8, que es la tabla que traduce los números de la computadora a letras, para que los acentos y la eñe se vean bien. La línea 5 pide que la página se ajuste al ancho de la pantalla, para que también funcione en un celular.

La línea 6 es el título: lo que lees en la pestaña del navegador. La línea 7 define el iconito de la pestaña, y lo curioso es que no apunta a un archivo: lleva el dibujo adentro, una estrellita. Y la línea 8 enlaza la hoja de estilos, estilo punto css. Ahí vive el color y la forma; de eso hablamos en el próximo episodio. La línea 9 cierra la cabeza.

### 4.2 El encabezado y la barra

[PANTALLA: líneas 10 a 21 resaltadas, con la página renderizada al lado]

En la línea 10 empieza body, el cuerpo: todo lo que se ve. La línea 11 es un comentario: texto que el navegador ignora y que sirve para nosotros.

Luego viene header, el encabezado. En la 13 está el logo, y fíjate que tiene un atributo onclick: cuando le haces clic, llama a una función que se llama inicio. Así el logo sirve para volver al principio.

La línea 14 abre nav, el menú de pasos, y le pone el id «pasos». Las líneas 15 y 16 son cinco pedacitos de texto: Pregunta, Búsqueda, Enfoque, Tarjetas y Mapa. Los cinco son iguales; solo cambia el nombre.

La línea 19 es la barra de progreso, como la de una descarga, y empieza en cero por ciento. Las líneas 20 y 21 son dos cajas vacías con id, reservadas para mensajes. Están vacías a propósito: JavaScript las va a llenar después.

### 4.3 La pantalla de inicio

[PANTALLA: líneas 23 a 37 resaltadas, con la pantalla de inicio al lado]

La línea 23 abre main, el contenido principal, y la 24 abre la primera section: la pantalla de inicio. Fíjate que lleva la clase «activo». Esa es la que se ve cuando abres la app.

Dentro hay un título grande, con h1, y un salto de renglón con br. Y la frase central de NexuZ: «filtra y acerca: no juzga», en negritas.

Después vienen dos cajas casi idénticas: Estudiante y Científico. Cada una tiene un onclick que llama a una función llamada elegirModo, y le manda la palabra «estudiante» o «cientifico». Es el mismo molde con textos distintos. Y abajo, un espacio para el historial de tus sesiones.

### 4.4 La pantalla de la pregunta: el formulario

[PANTALLA: líneas 39 a 63 resaltadas, con el formulario al lado]

Esta es la pantalla con más piezas. Un formulario es un conjunto de campos que la persona llena. En la línea 41 está la caja de texto, con input. Tiene un id «pregunta», un texto de ayuda gris, y un atributo que dice: si se pulsa Enter, llama a buscar.

Luego vienen las listas desplegables, con select. Cada opción es una etiqueta option, con dos cosas: el valor, que es lo que se manda al programa, y el texto, que es lo que lees tú. Por ejemplo, el nivel puede ser «Empiezo de cero», «Sé lo básico» o «Quiero profundizar».

En la línea 49 aparece details, un bloque que se abre y se cierra. Lo usamos para esconder los filtros avanzados y que la pantalla no se vea saturada. Adentro hay dos cajas de número para los años, una lista de idioma, una caja de texto de dos letras para el país, y una casilla de acceso abierto.

Más abajo, otro details con las fuentes extra. Las líneas 58 a 60 son tres casillas iguales: solo cambia el valor y el texto. Todas comparten la clase «extra», y eso le permite a JavaScript encontrarlas juntas. Y al final, dos botones: Atrás y Siguiente.

### 4.5 Espera y enfoque

[PANTALLA: líneas 65 a 78 resaltadas]

Las pantallas siguientes son más cortas, porque casi todo su contenido lo pone JavaScript. HTML solo deja los huecos con su id.

La pantalla de espera tiene tres span vacíos, que el CSS convierte en una animación; un título que dice «Pensando…»; y un botón que dice «Seguir sin LLM». El LLM es un programa de inteligencia artificial que corre en tu computadora; si tarda, el botón te deja continuar sin él.

La de enfoque tiene un título vacío, un párrafo vacío, un hueco para las opciones y un svg con id «mapa». SVG es un dibujo hecho con instrucciones escritas en texto, y ahí se va a pintar el mapa de documentos, donde los documentos parecidos quedan cerca.

### 4.6 Tarjetas y resultado

[PANTALLA: líneas 80 a 105 resaltadas]

En la pantalla de tarjetas hay una caja con el atributo draggable igual a true: eso significa que se puede arrastrar con el ratón. Y cuatro botones: Basura, Saltar, Deshacer y Me lo quedo. Los cuatro hacen lo mismo en esencia: llaman a una función. Cambian el nombre de la función y el texto.

La última pantalla es el resultado. Tiene un deslizador, con input de tipo range, para elegir cuántos conceptos se dibujan; una lista para elegir cuántos artículos van en la lista de lectura, con el diez ya marcado; dos huecos, uno para el grafo y otro para la lectura; y los botones para exportar y bajar la imagen.

### 4.7 El cierre

[PANTALLA: líneas 106 a 111 resaltadas]

Para terminar, el pie de página con los créditos y la licencia, y dos etiquetas script. La primera carga la biblioteca que dibuja el grafo, y la segunda carga app punto js, la lógica de la app. Van al final para que el HTML ya exista cuando JavaScript lo busque por su id. Y las líneas 110 y 111 cierran body y html.

## 5. Pruébalo tú

[PANTALLA: terminal con el comando; luego la salida de salida.txt]

Para comprobar que entendimos todo, escribí un script, que es un archivo corto con instrucciones para la computadora. Lee el HTML y cuenta sus piezas. Lo corres en la terminal, dentro de la carpeta principal del proyecto, con punto venv, Scripts, python punto exe, produccion, tutorial, ep13, demo punto py. Y esto es lo que salió de verdad.

Seis secciones: las seis pantallas, y solo la de inicio tiene la clase activo. Treinta y ocho elementos con id: esos son los huecos que JavaScript va a encontrar. Y en los formularios, nueve input, cinco select y once botones.

## 6. Resumen

[PANTALLA: viñetas que aparecen una a una]

Vamos a repasar. HTML marca la estructura de la página con etiquetas; no calcula ni da estilo. Las etiquetas se abren, se cierran y se anidan como cajas. Los atributos dan datos extra, y el id es un nombre único. En NexuZ, cada pantalla es una section, y solo la que lleva la clase activo se ve al inicio. Un formulario combina cajas de texto, listas, casillas y botones. Y muchos elementos están vacíos a propósito: JavaScript los va a llenar.

## 7. Ejercicio y despedida

[PANTALLA: texto del ejercicio]

Te dejo un ejercicio sencillo. Cuenta con tus propios ojos cuántos botones hay en la sección de espera y cuántos en la de tarjetas. La pista: espera está en las líneas 65 a 70, y tarjetas, de la 80 a la 91. Después comprueba tu respuesta con una copia del demo, sin tocar el archivo original. Y si todavía no te animas a correr código, contar con los ojos ya es un gran ejercicio.

[PANTALLA: enlace al archivo en GitHub y logo de NexuZ]

El archivo está en el repositorio de GitHub, y el enlace va en la descripción. En el próximo episodio le ponemos color y forma a este esqueleto con CSS. Gracias por acompañarme, y nos vemos pronto.

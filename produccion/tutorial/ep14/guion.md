# Guion · Episodio 14 · Frontend II: CSS y la interfaz de lujo

Duración estimada: 10–12 minutos a ritmo tranquilo. Voz cálida, primera persona.

---

## 0. Cortinilla

[PANTALLA: cortinilla de terminal con el texto `$ nexuz episodio 14 --css`, el cursor parpadea y se funde a la app NexuZ en la pantalla de inicio]

## 1. Bienvenida

Hola, qué gusto tenerte de vuelta. Soy Zeus, y este es el episodio catorce de «NexuZ desde cero».

[PANTALLA: portada del episodio, título «Frontend II: CSS y la interfaz de lujo»]

En el episodio anterior armamos con HTML el esqueleto de la página: las seis pantallas, los campos para escribir y los botones. Pero si lo abres así, sin más, se ve gris, plano, como un documento de los años noventa. Hoy le vamos a poner ropa. Vamos a leer un archivo que se llama estilo punto css, y vas a ver cómo unas pocas líneas lo convierten en una interfaz oscura, con tarjetas que se van volando.

Y quiero decirte algo antes de empezar: no necesitas haber programado nunca. Voy contigo paso a paso, y si algo suena raro, lo explico con calma.

## 2. ¿Qué es CSS?

[PANTALLA: a la izquierda la página sin estilo, a la derecha la app terminada; un deslizador las compara]

CSS significa «hojas de estilo en cascada». Suena complicado, pero la idea es muy sencilla. El navegador es el programa con el que ves páginas, como Edge o Chrome, y CSS le dice cómo se ve una página. De qué color es el fondo, qué letra usa, cuánto espacio hay entre las cajas, qué tan redondas son las esquinas y cómo se mueven las cosas.

Piensa en una casa. El HTML es la casa recién construida: tiene paredes, puertas y ventanas, pero está sin pintar. El CSS es la pintura, las cortinas y la luz. Y hay un truco muy cómodo: si decides cambiar el color de toda la casa, no repintas pared por pared; cambias la lata de pintura que todas comparten. En CSS esa lata se llama variable, y en un momento la vemos.

[PANTALLA: código `button { color: red; }` con tres etiquetas: «selector», «propiedad», «valor»]

Una regla de CSS tiene tres partes. Primero, a quién le hablamos: eso es el selector, aquí, «button», o sea, todos los botones. Después, entre llaves, qué queremos cambiar: la propiedad, «color». Y por último, el valor: «red», rojo. Así de simple: a quién, qué y cómo. Los dos puntos y el punto y coma son solo la puntuación de este idioma.

Un par de cosas más para que nada te suene raro. Las medidas: «px» son píxeles, los puntitos de la pantalla; «rem» es un múltiplo del tamaño de letra, así que dos rem es el doble; y el porcentaje es una parte del espacio disponible. Los colores como «gato cero e cero f uno tres» son códigos: cuánto rojo, verde y azul lleva cada uno. No hace falta calcularlos, se copian de un selector de color. Y las clases son como gafetes con nombre que el HTML le pone a cada elemento; en CSS, un punto antes del nombre quiere decir «los que tienen esta clase».

## 3. ¿Para qué lo usamos en NexuZ?

[PANTALLA: diagrama del flujo de NexuZ con la interfaz resaltada alrededor de todos los pasos]

El CSS no es un paso del cálculo. No busca artículos ni agrupa nada. Es lo que hace que todo ese flujo se sienta bien al usarlo. Está presente en todas las pantallas: la barra de pasos de arriba, las cajas para elegir enfoque, el mapa, las tarjetas y el grafo final.

Tres ideas te quiero dejar. Una: los colores, las letras y los tamaños viven en un solo lugar, y si quieres cambiar el aspecto de toda la app, tocas solo ese bloque. Dos: las fuentes, o sea, las letras, vienen dentro de la carpeta del proyecto, así que la app se ve igual aunque no tengas internet. Y tres: el movimiento. Las pantallas aparecen suavemente y las tarjetas se van a un lado u otro cuando decides.

Y como siempre: NexuZ filtra y acerca, no juzga. El diseño solo te ayuda a decidir con calma.

## 4. El código, línea por línea

[PANTALLA: editor con web/estilo.css abierto; el motor de recorrido va resaltando cada bloque]

El archivo tiene ciento veintitrés líneas. Lo vamos a recorrer por bloques, de poquito en poquito. No intentes memorizar nada: mira el resultado en pantalla, y si algo se te escapa, sigue adelante. Con la práctica se vuelve familiar.

### 4.1 Las variables en :root (líneas 1 a 19)

[PANTALLA: resaltar líneas 1–19; al lado, una paleta de colores que se va llenando]

Arriba hay un comentario: un texto que el navegador ignora y que sirve para nosotros. Dice que para cambiar el look, basta con editar el bloque «dos puntos root». Ese bloque es la raíz de la página, como la raíz de un árbol de la que cuelga todo lo demás, y ahí guardamos las variables. Una variable empieza con dos guiones y es un nombre para un valor.

Mira: «fondo» es casi negro; «panel» es un gris oscuro para cajas y tarjetas; «panel dos», un poco más claro, para cuando pasas el mouse; «borde», «texto» y «tenue» para líneas, letra normal y letra secundaria. Luego «acento», el morado de NexuZ, y «acento dos», un azul para los degradados. Después, verde para «me lo quedo», rojo para «basura» y un morado más oscuro para los artículos de pago.

También hay medidas: «radio», dieciséis píxeles, que decide qué tan redondeadas son las esquinas; «sombra», que da profundidad; las dos tipografías, y el tamaño base de la letra, diecisiete píxeles.

[PANTALLA: se cambia `--acento` a naranja y toda la app se repinta en vivo]

¿Y por qué tanto orden? Porque más abajo, cada vez que el código escribe «var» y el nombre, usa ese valor. El morado de acento se usa quince veces. Si lo cambio aquí, una sola línea, se cambia en quince lugares. Esa es la lata de pintura de la que hablábamos.

### 4.2 Fuentes locales (líneas 20 a 22)

[PANTALLA: resaltar líneas 20–22; abrir la carpeta web/fuentes con los cuatro archivos woff2]

Estas tres líneas empiezan con «arroba font-face», y dicen: «esta letra existe, y su archivo está aquí». La primera declara Atkinson Hyperlegible en grosor normal; la segunda, en negritas; la tercera, JetBrains Mono, la letra de terminal. Los archivos están en la carpeta de fuentes. Gracias a eso, la app no depende de internet para verse bien.

Un detalle curioso que encontré: en la carpeta hay también un archivo de JetBrains en grosor seiscientos, pero el CSS no lo usa. No pasa nada, solo es un archivo de más.

### 4.3 La base de la página (líneas 24 a 29)

[PANTALLA: resaltar líneas 24–29]

La línea veinticuatro usa un asterisco, que significa «todos los elementos». Dice que el ancho incluya el borde y el relleno. El relleno es el espacio entre el borde de la caja y lo que lleva adentro, como el hueco entre una foto y su marco. Es un truco común para que las cajas midan lo que uno espera.

Luego el body, el cuerpo de la página, donde vive todo lo que ves. Aquí aparece «display flex», una forma de acomodar cosas. Con «flex-direction column» apilamos el encabezado, el contenido y el pie, uno sobre otro, en una columna que ocupa toda la ventana. También se pone la letra y el color de texto con nuestras variables, y un fondo con un resplandor morado arriba a la derecha.

Después, el contenido principal: ancho máximo de mil doscientos píxeles y centrado, para que no se estire demasiado en pantallas grandes. Los enlaces van en morado y se subrayan al apuntarlos. Y los títulos tienen su jerarquía: el h2 grande y el h3 suave.

### 4.4 Encabezado y barra de pasos (líneas 31 a 41)

[PANTALLA: resaltar líneas 31–41; en la app, el encabezado se ilumina]

El encabezado también usa flex, pero en fila: la marca a la izquierda y los pasos a la derecha, con espacio entre ellos. Y si no caben, «flex-wrap» permite que pasen a otra línea; por eso en el celular se acomodan bien.

Los pasos son pastillas: letra chica, borde fino y un redondeo de noventa y nueve píxeles, que es tan alto que se vuelve una cápsula. Si el paso ya está hecho, se ve más claro; si es el actual, se rellena de morado.

Y la barra de progreso: una línea delgada, y adentro, un div, que es simplemente una caja sin nada especial, con un degradado, o sea, un color que se transforma poco a poco en otro, y la propiedad «transition width». Una transición suaviza un cambio. Cuando la barra crece, no salta: se desliza durante medio segundo.

### 4.5 Pantallas y animación de entrada (líneas 43 a 54)

[PANTALLA: resaltar 43–54; en la app se pasa de pantalla y la nueva sube mientras aparece]

Las pantallas están todas ocultas, con «display none», y solo la que tiene la clase «activo» se muestra. Cuando aparece, ejecuta la animación «entra» durante treinta y cinco centésimas de segundo.

Y aquí está esa animación, con «arroba keyframes»: parte de transparente y diez píxeles más abajo, y termina en su lugar. Por eso las pantallas suben un poquito mientras aparecen.

[PANTALLA: grabación lenta del cursor parpadeando en el texto de espera]

Más abajo hay otra animación divertida: el cursor de terminal. Con «after» le agregamos al texto un cuadrito, y con la animación «parpadea», a la mitad del tiempo su opacidad baja a cero: aparece, desaparece, aparece. Un cursor vivo con tres líneas.

También están las cajas, con «flex uno uno doscientos ochenta», que quiere decir: pueden crecer, pueden encogerse y miden doscientos ochenta de base. Y la clase «clic»: al pasar el mouse, la caja sube tres píxeles, su borde se vuelve morado y el fondo se aclara. Con la transición, todo ocurre suave.

### 4.6 Inicio y formularios (líneas 56 a 75)

[PANTALLA: resaltar 56–75; pantalla de inicio y luego el formulario con filtros]

La cabecera grande usa «clamp», que escoge un tamaño mínimo, uno ideal y un máximo: el título crece con la pantalla sin pasarse. Una palabra tiene degradado, con un truco: el fondo se recorta a la forma del texto y el color del texto se hace transparente.

En los formularios, los campos heredan la letra de la página y se visten de oscuro. Cuando haces clic en uno, se activa «focus»: aparece un borde morado y un halo, para que sepas dónde escribes.

[PANTALLA: redimensionar la ventana; las opciones de filtros pasan de varias columnas a una]

Y aquí aparece el segundo método de acomodo: grid, una cuadrícula. La línea setenta y tres dice: «haz columnas de al menos doscientos veinte píxeles, y cuantas quepan». En una pantalla ancha salen varias columnas; en el celular, una.

### 4.7 Botones, espera y enfoque (líneas 77 a 96)

[PANTALLA: resaltar 77–96; botones, luego los tres anillos girando]

Los botones se despojan del gris del navegador: negrita, esquinas redondas y un degradado de morado a azul. Al pasarles el mouse suben un píxel y brillan un poco más. Hay variantes: gris para lo secundario, verde para «me lo quedo» y rojo para «basura».

La espera es mi parte favorita. Son tres círculos, uno dentro de otro. Cada uno tiene solo el borde de arriba con color, y una animación «gira» que lo rota trescientos sesenta grados sin parar. Como cada uno tarda distinto, uno punto dos, uno punto ocho y dos punto cuatro segundos, nunca se alinean y parece algo vivo. Tres anillos, cero imágenes.

En el mapa, los puntos tienen una transición en su radio, y al apuntarlos crecen.

### 4.8 Las tarjetas que se van volando (líneas 98 a 105)

[PANTALLA: grabación de la app: arrastrar la tarjeta a la derecha, a la izquierda y hacia arriba, en cámara lenta]

Llegamos a lo que más se luce. La tarjeta tiene sombra, cursor de mano para agarrar y una transición de movimiento y opacidad de treinta y cinco centésimas.

Y después, tres clases. «Basura» la mueve ciento treinta por ciento a la izquierda, la gira catorce grados y la vuelve transparente. «Queda» hace lo mismo hacia la derecha. «Salta» la sube ochenta píxeles y la encoge un poquito.

El CSS solo describe cómo se ve cada estado. Quien decide cuándo ponerle la clase es JavaScript, otro lenguaje que hace que la página reaccione a lo que haces, y eso lo veremos en el siguiente episodio. Pero fíjate qué elegante: cambiar una palabra, la clase, basta para que la tarjeta vuele, gracias a la transición.

### 4.9 Resultado, insignias y avisos (líneas 107 a 123)

[PANTALLA: resaltar 107–123; el grafo, la lista de lectura y los avisos]

Para el resultado final, usamos flex otra vez: el grafo ocupa más espacio y la lista de lectura a su lado, con su propia barra de desplazamiento cuando es larga. Cada artículo es una cajita y, cuando eliges un nodo del grafo, se enciende en morado.

Y para cerrar, las insignias: píldoras pequeñas, verde para acceso abierto y morado para de pago. El aviso de error está oculto por defecto y solo aparece cuando algo falla. La franja del modo demo, igual: solo se ve en GitHub Pages. Y el pie de página, centrado.

## 5. Pruébalo tú

[PANTALLA: terminal con el comando, luego la salida real de salida.txt]

Ahora te toca. Abre la terminal, esa ventana de texto donde se escriben órdenes, dentro de la carpeta principal del proyecto, y escribe este comando: `.venv\Scripts\python.exe produccion\tutorial\ep14\demo.py`. Es un script corto que lee el archivo de estilo y lo cuenta.

Verás las dieciséis variables y cuántas veces se usa cada una; la acento, quince. Verás las tres fuentes con su tamaño, las tres animaciones, las seis reglas con transición, y cuántas veces se usa flex y grid: ocho y dos. Todo esto sale del archivo real, no lo inventé.

[PANTALLA: se edita el acento en el archivo, se recarga la página y todo se vuelve naranja]

Y si quieres verlo con tus ojos, cambia el acento por un naranja, guarda y recarga. Cuando termines, regresa el valor original.

## 6. Resumen

[PANTALLA: lista que aparece punto por punto]

Repasemos. CSS le dice al navegador cómo se ve la página; HTML dice qué hay. Una regla tiene selector, propiedades y valores. Las variables de root son un solo lugar para cambiar el look. Las fuentes son archivos locales. Flex acomoda en fila o columna, y grid en cuadrícula. Y con transiciones y keyframes, giran los anillos y vuelan las tarjetas.

## 7. Ejercicio

[PANTALLA: archivo estilo.css con la línea 14 resaltada]

Tu ejercicio: cambia la variable «radio», de dieciséis píxeles a cuatro, y recarga la app. Luego prueba con treinta. Y respóndete: ¿por qué bastó con tocar una sola línea? Pista: cuenta cuántas reglas usan esa variable.

## 8. Cierre

[PANTALLA: enlace al archivo en GitHub, y avance del siguiente episodio]

El enlace al archivo está en la descripción y en el libro. En el siguiente episodio vemos cómo JavaScript le da vida a todo esto: cómo sabe la página que arrastraste una tarjeta y qué le pide al servidor. Gracias por acompañarme. Nos vemos pronto.

[PANTALLA: cortinilla final con el logo NexuZ]

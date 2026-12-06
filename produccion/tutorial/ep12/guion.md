# Guion del episodio 12: El backend, un servidor local con la biblioteca estándar

Duración estimada: 10–12 minutos. Voz cálida, primera persona, sin prisa.

## Cortinilla

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 12 --backend»]

## Bienvenida (≈1 min)

Hola, qué gusto tenerte de vuelta. Soy Zeus y este es el episodio doce de «NexuZ desde cero».

[PANTALLA: portada del episodio, título «El backend: un servidor local con la biblioteca estándar»]

En el episodio anterior vimos cómo se encadenan los pasos del flujo de NexuZ. Todo eso vive en funciones de Python. Una función es un pedacito de código con nombre que hace una tarea. Pero tú no quieres abrir funciones en una terminal, esa ventana negra donde se escriben comandos: quieres una página con botones. Hoy vemos la pieza que une las dos cosas: el servidor. Es un archivo cortito y lo vamos a recorrer línea por línea. Si algo suena raro, tranquilo, tranquila: cada palabra nueva te la explico. Yo te acompaño.

## ¿Qué es un servidor? (≈2 min)

[PANTALLA: dibujo de una taquilla de cine; a la izquierda una persona («la página»), a la derecha la ventanilla («el servidor»)]

Un servidor es un programa que se queda esperando mensajes, los atiende y contesta. Imagínate una taquilla de cine. Tú llegas y dices «dos boletos»; la persona de la ventanilla te los da. La taquilla no sale a buscarte: espera a que llegues. Tú eres la página, lo que ves en pantalla. La taquilla es el backend, lo que trabaja por detrás.

[PANTALLA: aparecen las palabras una por una: ruta, petición, POST, JSON, puerto]

Vamos a usar unas palabras. Una ruta es la dirección que pides, como «/nueva» o «/historial»; es el nombre de la ventanilla. Una petición es el mensaje que manda la página. Hay un tipo que se llama GET, que quiere decir «dame esta página», y otro que se llama POST, que quiere decir «te mando datos, haz algo con ellos». JSON es un formato de texto para mandar datos, con llaves y comillas. Y el puerto es el número de la puerta por donde entra el mensaje; la nuestra es la 8000.

[PANTALLA: resaltar «127.0.0.1»]

Y una dirección más: 127.0.0.1. Significa «esta misma computadora». Un servidor ahí solo le contesta a tu equipo, a nadie más de tu red.

Para construirlo usamos un módulo que se llama http.server. Un módulo es un archivo de código que ya alguien hizo y que podemos traer a nuestro programa. Este está en la biblioteca estándar de Python, o sea, ya viene incluida: no instalamos nada. Es como una navaja suiza: no es la herramienta más sofisticada, pero ya la traes en el bolsillo.

## ¿Para qué lo usamos en NexuZ? (≈1 min)

[PANTALLA: diagrama del flujo de NexuZ, con el servidor en medio entre la página y las funciones]

El servidor no hace el análisis. Solo recibe y reparte. Cuando escribes tu pregunta y oprimes el botón, la página manda un POST a «/nueva». El servidor llama a la función que busca en OpenAlex, un catálogo abierto de artículos científicos, y regresa el resultado en JSON. Lo mismo ocurre en cada paso: el enfoque, la elección de grupos, las rondas de tarjetas, el grafo y la lista de lectura, y la exportación.

Además entrega la propia página. Y se encarga de algo más: si algo falla, la página avisa en lugar de congelarse, o sea, de quedarse trabada sin responder. Y recuerda nuestra frase: NexuZ filtra y acerca, no juzga. El servidor solo lleva y trae.

## El código, línea por línea (≈5 min)

[PANTALLA: abrir v3/servidor.py en el editor; recorrido por bloques con las anotaciones del motor de video]

### Importar las herramientas

Abrimos el archivo servidor punto py. La primera línea es un docstring, una descripción entre comillas triples. No hace nada, solo explica, como el letrero en la puerta de un cuarto.

Luego vienen los imports. «json» para convertir entre texto JSON y datos de Python. «os» para leer un ajuste del sistema, como una notita pegada en la computadora. «webbrowser» para abrir el navegador solo. «partial», que deja ya llenado un dato de una función, como una forma con tu nombre escrito de antemano; ahorita vemos para qué. Y de «http.server», las dos piezas del servidor: el servidor en sí y quien atiende cada petición. Después traemos la ruta de la carpeta principal. Traemos también los módulos «flujo» y «sesion», que hacen el trabajo de cada paso. Y por último «SinSaldo», un error propio que significa que se acabó la cuota de una fuente, es decir, las consultas gratis del día.

### La lista de rutas

[PANTALLA: resaltar el diccionario RUTAS]

Aquí está el corazón del mapa: un diccionario llamado RUTAS. Un diccionario es como un directorio telefónico: a cada nombre le toca un dato. Aquí, a cada dirección le toca una función. «/nueva» busca y crea la sesión. «/historial» lista las sesiones guardadas. «/abrir» retoma una sesión donde se quedó. Y siguen «/enfoque», «/elegir», «/ronda», «/resultado» y «/exportar». Ocho rutas, ocho ventanillas. Cada paso queda guardado en un archivo, así que puedes cerrar y volver después.

### Recibir lo que manda la página

[PANTALLA: resaltar la clase Manejador]

Definimos la clase Manejador. Una clase es un molde para crear objetos. Este hereda de SimpleHTTPRequestHandler, y heredar es como recibir una receta ya hecha. Es una ventaja: ya sabe entregar los archivos de la carpeta web, o sea, la página. Nosotros solo le agregamos lo nuestro: responder a los POST.

El método do_POST se ejecuta solo cuando llega un POST. Su primera línea hace tres cosas juntas. Una: lee el mensaje, tantos bytes como diga el encabezado Content-Length. Un byte es la unidad más pequeña de información, y el encabezado es una etiqueta que viaja con el mensaje. Dos: convierte esos bytes de JSON a un diccionario de Python. Tres: si el mensaje venía vacío, usa un diccionario vacío. Ya tenemos los datos que mandó la página.

### Despachar la ruta y atrapar errores

[PANTALLA: resaltar try y los dos except]

Ahora lo importante. Abrimos un try, que quiere decir «intenta esto; si falla, no te caigas». Adentro buscamos en RUTAS la dirección que pidió la página y llamamos a esa función con los datos. Lo que devuelva se guarda en «respuesta».

Si la función lanza SinSaldo, es decir, se acabó la cuota, armamos una respuesta con el texto del error y una marca «sin_saldo». La página lee esa marca y muestra un aviso grande. Y para cualquier otro error hay un except general: una ruta que no existe, un dato que falta. Ahí armamos una respuesta con una sola clave, «error». Esta es la red de seguridad. Gracias a ella, la página muestra el aviso y no se congela.

### Contestar en JSON

Y contestamos. Mandamos el código 200, que en el idioma de las páginas web quiere decir «todo bien». Lo mandamos incluso cuando hubo error. Así la página siempre recibe un JSON que puede leer, y el error va adentro. Ponemos el encabezado que avisa que es JSON en UTF-8, para que los acentos se vean bien. Cerramos los encabezados. Y escribimos la respuesta: convertimos el diccionario a texto JSON, lo pasamos a bytes y lo mandamos.

### Callar la bitácora

Un detalle: sobrescribimos log_message con un «pass», que quiere decir «no hagas nada». Ese método es la bitácora, el diario del servidor. Sin esto, la terminal se llenaría de renglones por cada clic. Con «pass», el servidor trabaja en silencio.

### Encender el servidor

[PANTALLA: resaltar la función iniciar]

La función iniciar crea el servidor en 127.0.0.1 y el puerto 8000. Aquí entra partial: el servidor crea el manejador él solo y no nos deja pasarle la carpeta, así que con partial se la dejamos puesta, la carpeta web. La palabra Threading en el nombre quiere decir que cada petición se atiende en su propio hilo. Piensa en una ventanilla extra: así una petición no hace esperar a las demás.

Imprimimos la dirección y cómo cerrar. Luego revisamos si existe una variable de entorno, es decir, un ajuste que vive fuera del programa, llamada NEXUZ_SIN_NAVEGADOR. Si no existe, abrimos el navegador en la dirección de NexuZ. Esa variable la usan las pruebas automáticas, que abren su propio navegador.

### Mantenerlo vivo y apagarlo bien

serve_forever pone al servidor a atender sin parar. Ahí se queda el programa. Y si oprimes Ctrl+C, en lugar de un error feo, entra el except y se imprime «NexuZ cerrado».

### El punto de arranque

Las últimas dos líneas preguntan si estamos corriendo este archivo directamente y, si es así, llaman a iniciar. Es el botón de encendido.

### NexuZ.bat

[PANTALLA: abrir NexuZ.bat]

¿Y cómo lo enciendes tú? Con el archivo NexuZ punto bat, que es una lista de comandos de Windows. Apaga el eco para que la ventana se vea limpia. Se mueve a su propia carpeta. Activa el entorno virtual, que es la cajita con el Python y las bibliotecas del proyecto, para usar justo las versiones que necesita. Corre el módulo v3.servidor. Y «pause» deja la ventana abierta por si algo falla y quieres leer el mensaje. Doble clic y listo.

## Pruébalo tú (≈1.5 min)

[PANTALLA: terminal, comando «.venv\Scripts\python.exe produccion\tutorial\ep12\demo.py»; mostrar la salida de salida.txt]

Para que lo veas con tus propios ojos, escribí un demo, un programita de demostración. Lo corres con el comando que ves en pantalla. Enciende un servidor en otro puerto, le manda peticiones POST de verdad y usa solo la caché de la consulta de geotermia, así que no gasta saldo.

Fíjate en la salida. Primero, las ocho rutas. Luego, un GET que entrega la página. Después, un POST a «/nueva» que regresa cien registros y guarda una sesión. Y al final, los errores: una consulta sin caché, una ruta que no existe, una sesión que no existe. En los tres casos el servidor contesta con un JSON que trae «error» y sigue vivo. Eso es lo que mantiene a la página sin congelarse.

## Resumen (≈45 s)

[PANTALLA: viñetas del resumen, una por una]

Resumamos. Un servidor espera mensajes y contesta. http.server viene con Python y no hay que instalar nada. RUTAS une cada dirección con su función. do_POST lee el JSON, llama a la función y responde con JSON. Los errores se vuelven un diccionario con «error», y el de saldo agotado lleva además «sin_saldo». Y 127.0.0.1 hace que solo tu computadora lo use.

## Ejercicio y cierre (≈45 s)

[PANTALLA: texto del ejercicio]

Tu ejercicio: en una copia del demo, nunca en el original, manda un POST a «/ronda» sin datos y mira qué contesta el servidor. La pista: copia la línea de la ruta inventada y cambia la ruta. Antes de correrlo, piensa: ¿la función de esa ruta necesita algún dato que no le mandamos?

En el siguiente episodio, empezamos con la página que habla con este servidor: el HTML. Gracias por acompañarme. Nos vemos pronto.

[PANTALLA: tarjeta final con «Siguiente episodio» y el enlace al archivo en GitHub]

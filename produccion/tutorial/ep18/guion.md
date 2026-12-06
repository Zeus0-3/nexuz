# Guion del episodio 18: Publicar, git, GitHub, licencias, Pages y Quarto

Duración estimada: 10–13 minutos. Voz cálida, en primera persona, sin prisa. Nota para la edición: el repositorio todavía no se publica; los comandos de subida son de ejemplo.

## 0. Cortinilla

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 18 --publicar»]

## 1. Bienvenida

[PANTALLA: logo de NexuZ; el diagrama del flujo completo con una flecha que sale de la app hacia una nube que dice «GitHub»]

Hola, bienvenida, bienvenido. En el episodio anterior vimos cómo se mide NexuZ con cinco temas reales, calificados a ciegas (los resultados reales aún están [RESULTADOS PENDIENTES]). Ya tenemos una app que funciona y un método honesto para medirla.

Hoy toca lo que convierte un proyecto que vive en mi computadora en algo que otras personas pueden ver, usar y aprender: publicarlo. Vamos a hablar de git, de GitHub, de licencias, de GitHub Pages y de Quarto. No necesitas haber programado nunca. Voy contigo paso a paso.

Una cosa que te ayuda: vas a ver algunos comandos. Un comando es una instrucción escrita que le das a la computadora, en una ventana de texto que se llama terminal, en lugar de hacer clic en botones. No tienes que memorizarlos; te explico cada uno.

[PANTALLA: aviso en pantalla «El repositorio aún no se publica: los comandos de subida son de ejemplo»]

Una aclaración honesta antes de empezar: mientras grabo esto, el repositorio de NexuZ todavía no está publicado. Así que los comandos de subida que vas a ver son de ejemplo. Lo que sí vamos a correr, de verdad, es un repositorio de juguete: uno de práctica, con archivos de mentira.

## 2. ¿Qué es git?

[PANTALLA: título «¿Qué es git?»; animación de un cuaderno de laboratorio con fotos fechadas]

Git es un programa que guarda el historial de un proyecto. Cada vez que llego a un punto que quiero recordar, le digo: guarda esta versión. Y git toma una foto de todos mis archivos. A esa foto se le llama commit. Lleva un mensaje que yo escribo, por ejemplo «agregué el mapa». Lleva también el nombre de quien la hizo, la fecha y un código corto que la identifica, como un número de folio.

Piensa en un cuaderno de laboratorio con fotos fechadas. Si algo sale mal, abres la foto de ayer y regresas a ese momento. Y como cada foto dice quién la tomó y cuándo, siempre se sabe cómo llegó el proyecto a donde está.

[PANTALLA: glosario que aparece palabra por palabra: repositorio, commit, rama, remoto, push]

Te dejo cinco palabras para el resto del episodio. Repositorio: la carpeta de un proyecto junto con todo su historial. Commit: una foto de la carpeta en un momento. Rama: una línea de historia, como un camino por el que van tus commits; la principal se llama main. Remoto: una copia del repositorio en otro lugar, por ejemplo GitHub. Y push: mandar tus commits al remoto.

[PANTALLA: logo de GitHub; el cuaderno sube a una repisa en una biblioteca]

GitHub es una página web donde se guardan repositorios de git. Git funciona en tu computadora, sin internet. GitHub es el lugar en internet donde dejas una copia. Sirve para compartirla, para que otras personas la descarguen, que se dice clonar, y para tener un respaldo. Si git es el cuaderno, GitHub es la repisa de la biblioteca donde lo pones. El repositorio de NexuZ está pensado para vivir en github punto com, diagonal, zeus cero guion tres, diagonal, nexuz.

## 3. ¿Para qué lo usamos en NexuZ?

[PANTALLA: línea de tiempo con cinco etiquetas que van apareciendo: git, gitignore, licencias, GitHub, Pages y Quarto]

Este episodio no cambia el flujo de la app. Entra al final, cuando ya hay algo que mostrar. Git guarda el historial del código y de los libros. El archivo gitignore le dice a git qué no guardar: las claves secretas, los datos de uso, los videos pesados. Los archivos LICENSE y NOTICE dicen de quién es NexuZ y qué se puede hacer con él. GitHub guarda la copia pública. Y GitHub Pages publica la demo y los libros, que arma Quarto.

Y esto conecta con una regla que traemos desde el principio: las claves van solo en el archivo punto env, y ese archivo nunca se sube. Esa protección la hace una línea del gitignore, y la vamos a ver en un momento.

## 4. Licencias, Pages y Quarto

[PANTALLA: título «Dar crédito y dejar abierto»; dos tarjetas: «GPL-3.0 · código» y «CC BY-SA 4.0 · contenidos»]

Antes del código, una idea importante. Cuando publicas algo, quien lo encuentra no sabe qué puede hacer con él: ¿copiarlo?, ¿modificarlo?, ¿venderlo? Una licencia es el texto que lo dice. Y si no hay licencia, casi nada está permitido: la gente no sabría si puede usarlo sin pedirte permiso.

NexuZ usa dos. Para el código, la GPL versión 3: puedes usarlo, estudiarlo, modificarlo y compartirlo, pero si compartes una versión modificada, tienes que dar crédito al autor original y dejarla abierta, con la misma licencia. Para los libros, los guiones, los videos y las figuras, usamos Creative Commons Atribución, Compartir Igual: da crédito y comparte igual.

¿Por qué esas dos? Porque dicen lo mismo en dos idiomas: da crédito y deja abierto. NexuZ nació de lo que aprendí con proyectos abiertos y con datos abiertos, como OpenAlex. Lo justo es que lo que se construya encima también quede abierto.

[PANTALLA: una página web con un candado verde y la dirección de GitHub Pages; luego el logo de Quarto sobre un libro]

Dos herramientas más. GitHub Pages convierte los archivos de un repositorio en una página web pública, sin que tengas que rentar un servidor, que es una computadora siempre encendida que entrega páginas a quien las pide. Sirve para páginas que ya están completas y no necesitan un programa corriendo detrás, como un cartel impreso. Eso es justo la demo grabada de NexuZ y los libros. Y Quarto es la herramienta que toma texto sencillo, escrito en archivos punto qmd, y lo convierte en un libro. Puede salir como página web, como PDF o como libro electrónico. Este libro que estás siguiendo está hecho con Quarto.

## 5. El código, línea por línea

[PANTALLA: título «El código, línea por línea»; se abre el archivo .gitignore con números de línea]

Hoy no hay Python. Son tres archivos de texto común, como una nota. Empezamos con gitignore, que tiene veinticuatro líneas. Su nombre empieza con punto y quiere decir «git, ignora esto». Cada línea es una regla: un nombre o un patrón de archivos que git no debe guardar. Es la lista de lo que no metes a la maleta.

### 5.1 Lo que nunca se sube (líneas 1 a 4)

[PANTALLA: líneas 1 a 4 de .gitignore; resaltar cada línea cuando se mencione]

La primera línea ignora la carpeta punto venv. Ahí viven las bibliotecas de Python instaladas; una biblioteca es un paquete de código ya hecho que tomamos prestado. Pesa mucho y se puede volver a crear con el archivo requirements, que es la lista de bibliotecas que el proyecto necesita.

La segunda, punto env, es la más importante del archivo. Ahí están las claves secretas. Con esta línea, mi clave jamás llega a GitHub, donde cualquiera podría leerla.

La tercera ignora las carpetas pycache, donde Python guarda copias ya traducidas de los scripts, que son los archivos de código. Y la cuarta ignora todo archivo que termine en punto pyc; el asterisco significa cualquier cosa. Es una segunda red de seguridad.

### 5.2 Datos y resultados (líneas 5 a 12)

[PANTALLA: líneas 5 a 12; las cuatro de datos se iluminan juntas]

Las líneas 5 a 8 son cuatro reglas casi iguales: la caché de OpenAlex, mis sesiones, mis etiquetas y los datos de nltk. Son cosas que la app genera al usarse; cada persona crea las suyas, y algunas son personales.

La línea 9 ignora el modelo entrenado, que es lo que el programa aprendió, guardado en un archivo que solo la máquina puede leer. La línea 10, resultados diagonal asterisco, ignora todo lo que haya dentro de la carpeta de resultados.

Y ahora mira la línea 11. Empieza con un signo de exclamación. Eso es una excepción: «esto sí, aunque una regla anterior lo ignore». Aquí rescata la carpeta de evaluación. Los resultados de la evaluación son parte del trabajo, y quien quiera revisarlos debe poder verlos. El orden importa: la excepción va después de la regla que ignora. La línea 12 ignora la copia de seguridad de la primera versión.

### 5.3 Producción pesada (líneas 13 a 18)

[PANTALLA: líneas 13 a 18]

La línea 13 empieza con un signo de gato: es un comentario. Git no la lee; está para las personas. Dice que los videos y las grabaciones se regeneran con los scripts. Dejar la razón escrita le ayuda a quien lea esto dentro de seis meses, que quizá sea yo mismo.

La línea 14 ignora cualquier carpeta salida dentro de producción, a la profundidad que sea; los dos asteriscos significan «cualquier cantidad de carpetas en medio». Y las líneas 15 a 18 son cuatro reglas iguales: nada de mp4, webm, wav ni m4a. GitHub limita el tamaño de los archivos, y el video final va en YouTube.

### 5.4 Libros y herramientas (líneas 19 a 24)

[PANTALLA: líneas 19 a 24]

La línea 19 ignora node_modules. De la 20 a la 22 ignoramos lo que sale de compilar los libros. Compilar es armarlos a partir del texto fuente, como hornear un pastel a partir de la receta. Lo que se ignora es el libro armado, el sitio armado y los archivos temporales de Quarto. Lo importante es el texto fuente, de donde se regenera todo. La línea 23 es otra excepción, una precaución: hoy ninguna regla ignora la carpeta de pozos de evaluación, pero así no se pierde si algún día se agrega una regla general, y la 24 ignora las salidas de las pruebas.

### 5.5 NOTICE.md (título, dueño y licencias)

[PANTALLA: se abre NOTICE.md; líneas 1 a 3, luego 5 a 10]

El segundo archivo es NOTICE, el aviso. Está escrito en Markdown, un formato sencillo donde el signo de gato hace títulos, los dobles asteriscos hacen negritas y el guion hace listas.

Arriba dice el nombre del proyecto, el año y quién lo escribió. Dejar claro quién es el autor es lo que permite pedir crédito después.

Luego vienen las dos licencias. La primera, para el código, GPL tres: usarlo, estudiarlo, modificarlo y compartirlo; si distribuyes una versión modificada, das crédito y la publicas con el código abierto. La segunda, para libros, informe, guiones, videos y figuras, Creative Commons BY-SA. Atribución, compartir igual.

### 5.6 NOTICE.md (cómo dar crédito y terceros)

[PANTALLA: líneas 12 y 13; luego 15 a 20]

La siguiente sección dice cómo dar crédito, con una cita lista para copiar y pegar. Pedir crédito sirve de poco si no dices cómo hacerlo.

Y al final, los terceros, porque nadie trabaja solo. vis-network, que dibuja el grafo, tiene doble licencia Apache o MIT. Los metadatos de OpenAlex, que son los datos que describen cada artículo, son de dominio público: cualquiera puede usarlos sin pedir permiso. Las bibliotecas de Python tienen sus propias licencias. Y reconozco a Polaris como inspiración metodológica, aclarando con honestidad que no copié su código: tomé la idea, no el programa.

### 5.7 LICENSE (solo el encabezado)

[PANTALLA: LICENSE con 674 líneas; zoom a las primeras seis]

El tercer archivo es LICENSE. Es larguísimo, seiscientas setenta y cuatro líneas, porque es el texto legal completo de la GPL tres, tal como lo publica la Free Software Foundation. Solo leemos el encabezado.

La primera línea es el nombre: Licencia Pública General de GNU. La segunda, la versión: la tres, del veintinueve de junio de 2007; por eso se escribe GPL guion tres punto cero. La cuarta dice que los derechos de ese texto son de la Free Software Foundation. Y la quinta y sexta dicen que se puede copiar y repartir este documento tal cual, pero no cambiarlo. Por eso el archivo se copia entero y no se edita.

## 6. Pruébalo tú

[PANTALLA: terminal con el comando; luego la salida de salida.txt, bloque por bloque]

Para comprobar lo que vimos, escribí un demo, un programa pequeño. Como el repositorio aún no se publica, crea uno de juguete en una carpeta temporal que se borra sola. Copia el gitignore real y crea archivos de mentira. Después hace un commit de verdad. No toca el repositorio de NexuZ, así que no puedes romper nada. Lo corres, desde la carpeta principal del proyecto, que llamamos la raíz, desde la raíz con punto venv, Scripts, python punto exe, produccion, tutorial, ep18, demo punto py. Y esto es lo que salió.

[PANTALLA: resaltar «.gitignore:2:.env»]

Fíjate: el archivo punto env queda ignorado por la línea 2. Mi clave no se publicaría.

[PANTALLA: resaltar borrador.txt y final.csv]

El borrador de resultados se ignora por la línea 10, pero el archivo de la carpeta de evaluación sí se publica, gracias a la excepción de la línea 11.

[PANTALLA: resaltar el commit y la lista de cuatro archivos]

Y el commit guardó solo cuatro archivos: justo los que no estaban ignorados. El código corto del commit puede variar en tu computadora.

[PANTALLA: tres comandos con el rótulo «ejemplo, no se ejecutan»]

Al final, los comandos de subida, de ejemplo. git remote add origin, con la dirección del repositorio, le dice a git dónde está el remoto. git branch guion M main pone el nombre main a la rama. Y git push guion u origin main manda el historial a GitHub. Para los libros, Quarto trae su propio comando, quarto publish gh-pages. Todavía no los corremos.

## 7. Resumen

[PANTALLA: viñetas que aparecen una a una]

Repasemos. Git guarda el historial en commits: fotos con mensaje, autor y fecha. GitHub guarda la copia pública, y push la sube. El gitignore lista lo que git no debe guardar: claves, datos de uso, videos, libros armados; el signo de exclamación marca excepciones y el gato, comentarios. La GPL tres protege el código y Creative Commons BY-SA los contenidos: las dos dicen da crédito y deja abierto. NOTICE dice de quién es NexuZ y cómo citarlo; LICENSE es el texto legal completo. GitHub Pages publica la demo y los libros, y Quarto arma los libros.

## 8. Ejercicio y despedida

[PANTALLA: texto del ejercicio]

Te dejo un ejercicio sencillo, para que lo pruebes a tu ritmo. Sin tocar el gitignore de NexuZ, adivina: ¿se subiría a GitHub un archivo llamado datos, sesiones, ayer punto json? ¿Y uno llamado resultados, evaluacion, notas punto md? Después compruébalo con una copia del demo. La pista: mira las líneas 6, 10 y 11, y agrega esos dos archivos junto a los demás.

[PANTALLA: enlaces a los tres archivos en GitHub y logo de NexuZ]

Los archivos van a estar en el repositorio de GitHub, y los enlaces van en la descripción. Gracias por acompañarme hasta aquí, y por querer que lo que construyes quede abierto para otras personas. Nos vemos pronto.

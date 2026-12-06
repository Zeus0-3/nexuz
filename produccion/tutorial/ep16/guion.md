# Guion del episodio 16: Exportar a Obsidian, BibTeX y RIS

Duración estimada: 8 a 10 minutos (unas 1 100 palabras a ritmo tranquilo). Voz cálida, en primera persona.

## 0. Cortinilla (0:00)

[PANTALLA: cortinilla de terminal con el texto `$ nexuz episodio 16 --exportar`]

Hola, qué gusto que estés aquí. Soy Zeus y este es el episodio dieciséis de «NexuZ desde cero».

## 1. Bienvenida (0:15)

[PANTALLA: repaso rápido del episodio 15, el grafo de conceptos y la lista de lectura]

En el episodio anterior vimos cómo la página conversa con el servidor, que es el programa que trabaja detrás de la página. Uno de sus botones era el de exportar.

Fíjate: tu mapa de estudio y tu lista de lectura viven dentro de la aplicación. Y tú, seguramente, ya tienes un lugar donde guardas tus notas y tus lecturas.

Hoy damos el último paso del flujo: sacar tu trabajo de NexuZ y llevarlo a donde ya trabajas. Vamos a leer un archivo de unas ochenta líneas. Si nunca has programado, tranquilo. Lo hacemos juntos, línea por línea, y cada palabra rara la explico la primera vez que aparece.

## 2. ¿Qué es exportar? (1:15)

[PANTALLA: ilustración de una receta en una hoja estándar que pasa de un cuaderno a otro]

Exportar es guardar tu trabajo en un formato que otro programa sabe abrir. Piensa en una receta. Tu cuaderno y el de tu amiga son distintos, pero si los dos entienden la misma hoja, la receta viaja sin perderse.

[PANTALLA: tres tarjetas, una por formato: .md, .bib, .ris]

Usamos tres «hojas estándar». La primera es Markdown, un archivo .md. Es texto sencillo: un numeral al inicio de una línea hace un título, y una palabra entre dobles corchetes hace un enlace. Obsidian es un programa de notas que lee esos enlaces y dibuja con ellos su propio mapa de ideas.

La segunda es BibTeX, un archivo .bib: una lista de referencias bibliográficas, muy usada con LaTeX, un programa para escribir documentos científicos. La tercera es RIS, un archivo .ris: otra lista de referencias, que Zotero, Mendeley, EndNote y Rayyan pueden importar.

¿Y qué es eso? Un gestor de referencias es simplemente un programa que guarda los artículos que lees y te arma la bibliografía.

## 3. ¿Para qué lo usamos en NexuZ? (3:00)

[PANTALLA: diagrama del flujo con el último paso «exportar» resaltado]

Entra al final del flujo. Cuando pulsas exportar, NexuZ guarda en la carpeta resultados tres archivos con el mismo nombre: la nota, el BibTeX y el RIS. Los tres llevan tu lista de lectura, no los cien documentos de la búsqueda. Así tu revisión sigue en tus herramientas, sin copiar y pegar.

Una palabra que va a salir mucho: sesión. Una sesión es una vuelta completa de trabajo en NexuZ, con tu pregunta, los documentos, los conceptos y tu lista. NexuZ la guarda en un archivo de texto con datos ordenados.

Y recuerda nuestra frase: NexuZ filtra y acerca, no juzga. Exportar no dice que un artículo sea bueno; solo te lo entrega ordenado y en un formato cómodo. Una aclaración: la imagen del grafo no sale de este archivo, se baja desde el navegador.

## 4. El código, línea por línea (4:00)

[PANTALLA: archivo `v3/exportar.py`, con el resaltado avanzando por bloques]

Abrimos el archivo. Arriba hay una presentación entre comillas triples. Python no la ejecuta: es para las personas, como la portada de un libro.

Luego vienen las importaciones, que son pedirle prestadas herramientas a Python. json sirve para leer las sesiones. re sirve para limpiar apellidos. sys sirve para leer lo que escribes en la terminal, esa ventana donde le das órdenes a la computadora con el teclado. Y Path sirve para manejar rutas, o sea, la dirección de un archivo o una carpeta.

Después, dos variables. Una variable es una cajita con nombre donde guardamos un dato. Aquí guardamos la carpeta principal del proyecto y la carpeta resultados.

[PANTALLA: función `marca`, con los tres emojis]

Ahora la primera función, `marca`. Una función es una receta con nombre: la escribimos una vez y la usamos muchas. Esta receta devuelve una etiqueta de acceso. Verde si el artículo es abierto, morado si es de pago, y blanco si no se sabe.

Son tres casos y no dos, porque una caché vieja puede no traer el dato. Una caché es una copia guardada de hace tiempo.

[PANTALLA: función `a_markdown`, resaltando los dobles corchetes]

Ahora `a_markdown`. Empieza una lista de líneas, que es como una hoja donde anotamos renglón por renglón. El primer renglón es un título, que es tu pregunta.

Luego, si hay conceptos, escribe una viñeta por cada uno, con dobles corchetes. Eso es lo que Obsidian convierte en un punto de su mapa de ideas.

Después viene un ciclo, que es repetir lo mismo para cada elemento. Para cada documento escribe una línea con el título como enlace, el año, el tipo y la marca de acceso. Gracias al ciclo, escribimos el código una sola vez y sirve para los cien artículos. Al final une todo en un solo texto.

[PANTALLA: funciones `clave_bib` y `a_bibtex`]

`clave_bib` inventa una clave única, como un apodo para cada artículo: apellido del primer autor, año y un número. Por ejemplo, Bisoniya dos mil quince, guion bajo, uno.

Luego `a_bibtex` arma una entrada por documento. Decide si es libro o artículo y une los autores con la palabra «and». Quita el prefijo del DOI, que es el identificador permanente del artículo. Y escribe solo los campos que tienen valor.

[PANTALLA: función `a_ris`, con las etiquetas TY, AU, TI resaltadas]

`a_ris` hace algo parecido, pero con etiquetas de dos letras: TY para el tipo, AU para cada autor, TI para el título, PY para el año, y así. Cada registro termina con ER.

Fíjate en un truco. En vez de repetir el mismo código seis veces, armamos una lista de parejas, etiqueta y valor, y la recorremos con un ciclo.

[PANTALLA: función `guardar` y el bloque final]

Por último, `guardar` crea la carpeta si no existe. Arma un nombre base con el id de la sesión, que es la fecha y la hora en que se creó. Y escribe los tres archivos, cambiando solo la extensión, o sea, lo que va después del punto.

El bloque del final permite correr el archivo desde la terminal, pasándole una sesión.

## 5. Pruébalo tú (8:00)

[PANTALLA: terminal con el comando `.venv\Scripts\python.exe produccion\tutorial\ep16\demo.py`]

Ahora corramos el demo, que es un programa corto de prueba. Abre la terminal dentro de la carpeta NexuZ y escribe el comando que aparece en pantalla y en el libro. No te preocupes por copiarlo a mano: está en el libro para que lo pegues.

El demo usa la sesión de geotermia que ya tenemos guardada, así que no necesita internet.

[PANTALLA: salida real de `salida.txt`, resaltando cada sección]

Primero vemos que la sesión tiene cien documentos y cuarenta conceptos. Después, las tres marcas de acceso. Luego, el principio de la nota: el título, y los conceptos entre dobles corchetes. Aquí está la clave del primer artículo, Bisoniya dos mil quince guion bajo uno, su entrada BibTeX y su registro RIS. Y al final, los tres archivos guardados con su tamaño.

[PANTALLA: resaltar «⚪ sin dato» en los documentos]

Una observación honesta: todos los documentos salen con «sin dato». ¿Por qué? El demo pasa la sesión tal cual, y ahí el dato se llama `acceso_abierto`. Pero `marca` busca uno llamado `abierto`. Es como buscar a Ana en la agenda cuando la anotaron como Anita: no la encuentra y responde «no sé».

En la aplicación no pasa, porque el servidor copia ese dato antes de exportar. Ahí sí aparecen las marcas verde y morada. Y no afecta a las referencias.

## 6. Resumen (9:15)

[PANTALLA: viñetas del resumen, una por una]

Repasemos. Exportar es entregar tu sesión en formatos que otros programas entienden. `a_markdown` crea la nota con enlaces para Obsidian. `a_bibtex` crea entradas con una clave única. `a_ris` crea registros que Zotero y Mendeley importan. Y `guardar` escribe los tres archivos con el mismo nombre y distinta extensión.

## 7. Ejercicio y despedida (10:00)

[PANTALLA: texto del ejercicio]

Te dejo un ejercicio sencillo. Agrega al demo una línea que cuente cuántas entradas «@article» tiene el BibTeX de la sesión. Antes de correrlo, piensa: ¿esperas exactamente cien? La pista está en el libro. Y si te equivocas, no pasa nada: así se aprende.

[PANTALLA: enlace al archivo en GitHub y cortinilla de cierre]

Todo el código está en el repositorio; el enlace va en la descripción. Gracias por acompañarme hasta aquí. Nos vemos en el siguiente episodio.

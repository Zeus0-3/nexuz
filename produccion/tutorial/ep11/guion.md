# Guion del episodio 11: Sesiones y el flujo completo

Duración estimada: 11–13 minutos. Voz cálida, primera persona, sin prisa.

## Cortinilla

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 11 --flujo»]

## Bienvenida (≈1 min)

Hola, qué gusto tenerte de vuelta. Soy Zeus y este es el episodio once de «NexuZ desde cero».

[PANTALLA: portada del episodio, título «Sesiones y el flujo completo»]

En el episodio anterior vimos cómo NexuZ dibuja el grafo de conceptos y arma la lista de lectura. Esas piezas ya existen, pero andan sueltas, como los ingredientes sobre la mesa antes de cocinar. Hoy las juntamos. Vamos a ver dos cosas. Primero, cómo NexuZ guarda todo lo que haces para que puedas volver mañana. Y segundo, cómo el flujo completo te lleva de una pregunta vaga hasta unos archivos que te llevas a casa. Y te prometo algo: no necesitas saber programar. Cada palabra nueva te la explico antes de usarla. Vamos paso a paso y yo voy contigo.

## ¿Qué es una sesión? (≈2 min)

[PANTALLA: dibujo de un videojuego con el letrero «Partida guardada»: imagen genérica (ilustrativa)]

Piensa en un videojuego. Cuando lo apagas, guarda en qué nivel ibas, qué objetos tenías y cuánta vida te quedaba. Mañana lo abres y sigues justo ahí. Una sesión de NexuZ es eso: la partida guardada de una búsqueda.

¿Y qué guarda? Tu pregunta, los cien artículos que trajo OpenAlex, los grupos que encontró, las tarjetas que dejaste o tiraste, y hasta la última pantalla que viste.

[PANTALLA: archivo .json abierto en el Bloc de notas, resaltando llaves y valores]

¿Dónde lo guarda? En un archivo JSON. JSON es solo una forma de escribir datos como texto: nombres y valores entre llaves. Por ejemplo, el nombre «paso» con el valor «buscado». Lo puedes abrir con el Bloc de notas y leerlo con tus propios ojos. Y Python es el lenguaje en el que está escrito NexuZ. En Python, ese conjunto de nombres y valores se llama diccionario: una cajita con etiquetas, donde pides cada cosa por su nombre. En el código, la sesión se llama simplemente «s», una sola letra para escribir menos.

[PANTALLA: diagrama de una caja con etiquetas «pregunta», «registros», «paso», «rondas»: ilustrativo]

Tres palabras más y ya. Una función es un paso con nombre, como una receta con título: le das los ingredientes y te entrega el platillo. El flujo es el camino que recorre la sesión de principio a fin. Y un módulo es un archivo de código que otro archivo puede traer para usarlo, como un cajón de herramientas.

## ¿Para qué lo usamos en NexuZ? (≈1 min 30 s)

[PANTALLA: diagrama del flujo completo, resaltando «enfoque», «tarjetas», «resultado», «exportar»]

Aquí entra casi todo el camino de NexuZ. Pregunta, búsqueda, limpieza y TF-IDF, K-means, la pregunta de enfoque, las tarjetas en tres rondas, el grafo con la lista de lectura, y exportar. Casi todos esos pasos ya los conocemos de episodios anteriores. Lo nuevo es quién los coordina. Por un lado, el director de orquesta, que los llama en orden: es el archivo flujo punto py. Por el otro, la libreta donde se anota todo: es sesion punto py. Y si algún nombre se te olvidó, te lo recuerdo: TF-IDF convierte los textos en números, K-means los junta en grupos parecidos, y Rocchio acerca tu búsqueda a lo que te gustó.

Y te recuerdo la frase de NexuZ: filtra y acerca, no juzga. Nada de este flujo decide si un artículo es bueno. Solo te acerca a lo que te interesa, y tú decides.

## El código de sesion.py, línea por línea (≈3 min)

[PANTALLA: archivo v3/sesion.py, recorrido de código por bloques, resaltando cada línea al nombrarla]

Vas a ver el código en pantalla y yo lo voy leyendo contigo, línea por línea. No necesitas apuntar nada. Empezamos con sesion punto py. Arriba, los utensilios: a eso se le llama importar, y es decirle a Python «tráeme esta herramienta». Traemos json, para guardar y leer; datetime, para la fecha y la hora; y las fuentes de búsqueda. Después, dos datos fijos. Uno es la carpeta donde viven las sesiones. El otro es un diccionario con lo que cambia cada intención en la búsqueda.

La función buscar ya la vimos en el episodio cuatro, así que solo te recuerdo la idea: le pide los artículos a OpenAlex, y si el usuario encendió fuentes extra, también a ellas. Si una falla, anota un aviso y las demás siguen, igual que cuando una puerta está cerrada y pruebas la siguiente.

[PANTALLA: bloque «nueva», resaltando línea por línea]

Ahora sí, lo nuevo. La función «nueva» es donde nace una sesión. Busca los artículos y los guarda en la sesión. Anota que el paso es «buscado». Le pone de id la hora de ahora, con año, mes, día, hora, minuto y segundo. Un id es un nombre único, como el número de una credencial. También guarda una fecha fácil de leer. Y al final llama a guardar.

[PANTALLA: bloque «guardar»]

Y «guardar» es la función más importante del archivo. Crea la carpeta si no existe. Convierte la sesión a texto JSON, con los acentos bien conservados. Y la escribe en un archivo con el nombre del id. Fíjate: es la única que escribe en el disco, o sea, en tu computadora. Todos los pasos del flujo la reusan. Por eso la sesión se puede retomar en cualquier paso.

[PANTALLA: bloque «historial y abrir»]

Para retomarla, tenemos «abrir», que lee el archivo y lo convierte otra vez en diccionario. Y «historial», que lista las sesiones anteriores, la más nueva primero, pero solo con cinco datos de cada una, sin los cien artículos, para que la lista sea ligera.

## El código de flujo.py, línea por línea (≈4 min)

[PANTALLA: archivo v3/flujo.py, recorrido de código por bloques]

Ahora flujo punto py. Es más largo, pero no te asustes: tiene un patrón muy sencillo que se repite en cada paso. Abrir la sesión, hacer su parte, y guardar. Un ayudante llamado «vista» se encarga del guardado. Cada pantalla que ve la persona se guarda dentro de la sesión. Esa es la clave para retomar.

[PANTALLA: bloque «enfoque»]

El primer paso es «enfoque». Si ya estaba calculado, devuelve lo guardado y no repite nada. Si no, hace varias cosas en orden. Quita los artículos repetidos. Vuelve a armar la matriz TF-IDF, que es la tabla de números de los textos. Elige el número de grupos con K-means. Y le pone nombre a cada grupo con sus tres palabras más características. Luego viene la única llamada de toda la sesión al modelo de lenguaje local, que es como un chat de inteligencia artificial en tu computadora. Su trabajo es escribir la pregunta de enfoque. Si la persona pidió seguir sin el modelo, usamos el respaldo, que siempre está disponible. Después calcula las coordenadas para el mapa y guarda la pantalla.

Hay un detalle fino, y si no lo captas a la primera, no pasa nada. Mientras el modelo pensaba, la persona pudo pulsar «seguir sin modelo». Por eso, antes de guardar, el código vuelve a abrir la sesión. Si ya se avanzó, respeta lo que ya existe.

[PANTALLA: bloque «consulta»]

La función «consulta» convierte en números lo que buscas, para que la computadora pueda medir qué tan parecido es cada artículo. Toma el texto acotado, que es tu pregunta más precisa. Le suma el centro del grupo que elegiste y unas pistas según tu intención. Y al final aplica Rocchio con lo que dejaste y lo que tiraste.

[PANTALLA: bloque «elegir»]

En «elegir», la persona escoge una opción y aparece la ronda uno, a ciegas. Se arman tres rankings, o sea, tres listas ordenadas: una por palabras clave, otra con el orden de OpenAlex y otra de NexuZ. Se juntan los diez primeros de cada una. Se revuelven con una semilla fija, que es un número que hace que el azar salga siempre igual. Así la persona no sabe qué sistema trajo cada artículo. Por eso las tarjetas de la ronda uno no llevan el «por qué».

Y aquí vive el modo general, el de la evaluación. Si llega la marca «general», en lugar de acotar la pregunta a un grupo, se usa la pregunta tal cual, y la opción vale menos uno.

[PANTALLA: bloque «ronda»]

En «ronda» se guarda lo dejado y lo tirado. Con Rocchio se reordenan los mismos documentos y se traen diez tarjetas nuevas, que no se hayan visto. El máximo son tres rondas, aunque la persona puede terminar antes.

[PANTALLA: bloques «resultado» y «exportar_sesion»]

«Resultado» arma el grafo de conceptos y la lista de lectura. Para la lista usa MMR, que escoge artículos cercanos a lo que buscas pero distintos entre sí, para que no se repita lo mismo. A cada documento le pone las palabras que lo acercan a tu consulta. Y «exportar_sesion» toma esa lista corta y la convierte en tres archivos. Uno en markdown, que es texto sencillo que puedes leer en cualquier lado. Y dos, bib y ris, que son formatos que los gestores de referencias, como Zotero, saben abrir.

## Pruébalo tú (≈1 min 30 s)

[PANTALLA: terminal, comando `.venv\Scripts\python.exe produccion\tutorial\ep11\demo.py` y su salida real (salida.txt)]

Vamos a verlo funcionando. Desde la carpeta principal del proyecto corre el demo del episodio. Usa solo la caché, que son respuestas de OpenAlex que ya teníamos guardadas, y guarda todo en una carpeta temporal. Así que no gasta saldo ni toca tus sesiones.

Mira, no tienes que entender cada línea que sale; solo fíjate en lo importante. La sesión nace en el paso «buscado» con cien registros, y su archivo existe. «Enfoque» encuentra seis grupos y, si lo llamo otra vez, devuelve lo mismo al instante. La ronda uno muestra veintiséis tarjetas, y ninguna trae el «por qué». En la ronda dos llegan diez tarjetas nuevas, ninguna repetida. Al terminar, la lista de lectura tiene diez documentos y el grafo tiene cuarenta y un nodos, que son los puntos del mapa de conceptos. Además se crean los tres archivos de exportación. Y en modo general, la opción vale menos uno.

## Resumen (≈1 min)

[PANTALLA: lista de viñetas del Resumen, una por una]

Repasemos con calma. Una sesión es un diccionario que se guarda como archivo JSON. Guardar es la única función que escribe, y abrir la lee. Por eso se puede retomar en cualquier paso. El flujo va de enfoque a elegir, a rondas, a resultado y a exportar. La ronda uno es a ciegas. Hay una sola llamada al modelo por sesión, con respaldo siempre listo. Y exportar entrega tres archivos.

## Ejercicio y cierre (≈1 min)

[PANTALLA: texto del Ejercicio del capítulo]

Te dejo un ejercicio sencillo. Cambia en una copia del demo la carpeta temporal por una carpeta tuya, corre otra vez, y abre con el Bloc de notas el archivo JSON de la sesión. Cuenta cuántas llaves tiene al terminar, o sea, cuántas etiquetas, y compáralas con las que tenía cuando acababa de nacer. Piensa antes: ¿deberían ser más o menos? La pista está en el libro. Y si algo no te sale a la primera, tranquilo: equivocarse es parte de aprender.

[PANTALLA: pantalla final con el enlace al capítulo y al repositorio, «Próximo episodio: el backend»]

Con esto ya sabes cómo NexuZ recuerda y cómo camina de una pregunta a una lista. En el siguiente episodio vemos el backend, el servidor que le habla al navegador. Gracias por acompañarme. Nos vemos pronto.

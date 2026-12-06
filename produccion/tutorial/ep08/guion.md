# Guion — Episodio 08: El LLM local: una sola llamada con respaldo

Duración estimada: 10–12 minutos (unas 1,600 palabras a ritmo tranquilo). Voz cálida, primera persona.

## Apertura

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 08 --llm»]

Hola, ¿cómo estás? Qué gusto verte otra vez. Soy Zeus. En el episodio anterior vimos por qué agrupamos los artículos como lo hacemos y qué nos dicen esos grupos.

Hoy damos un paso que a mucha gente le emociona: vamos a usar un LLM, un modelo de inteligencia artificial que corre en mi propia computadora. Pero te aviso desde ahora: la parte interesante no es llamar al modelo. Es qué hacemos cuando el modelo falla. Y si nunca has programado, tranquila, tranquilo: cada palabra rara te la explico la primera vez que aparezca.

[PANTALLA: título «El LLM local: una sola llamada con respaldo»; debajo, un archivo corto: v3/llm.py, 62 líneas]

Vamos a leer un archivo muy corto, v3/llm.py, de 62 líneas. Despacito, sin prisa.

## ¿Qué es un LLM y qué es Ollama?

[PANTALLA: dibujo de un colega leyendo muchos libros, con un globo de diálogo]

Un LLM, que viene del inglés «large language model», o modelo grande de lenguaje, es un programa que leyó muchísimo texto y aprendió a predecir qué palabra sigue después de las anteriores. Con eso puede redactar respuestas, resumir, proponer ideas.

Piénsalo como un colega muy leído y muy rápido, pero que a veces se equivoca con total seguridad. Sirve para sugerir. No sirve para dar sentencias.

[PANTALLA: logotipo de Ollama junto a una laptop; flecha que dice «tus textos no salen de tu máquina»]

Ollama es una aplicación que descarga y corre esos modelos en tu propia computadora. Es como tener al colega sentado en tu escritorio, en vez de llamarlo por teléfono a otra ciudad. Tus textos no salen de tu máquina. La contra: tu computadora no es un centro de datos, así que a veces tarda. Mucho.

Con esto hay tres ideas más que aparecen en el código. Las nombro aquí rápido, y luego las vemos en acción, así que no te preocupes si no las atrapas todas ahorita.

[PANTALLA: tres tarjetas animadas: JSON, hilo, respaldo]

Primera: JSON. Es una forma de escribir datos con nombres y valores, como un formulario con campos. Un esquema JSON describe qué campos debe tener ese formulario.

Segunda: un hilo. Es un ayudante que trabaja aparte mientras el programa principal sigue. Lo usamos para poder dejar de esperar al modelo si se tarda demasiado.

Y tercera: un respaldo. Un plan B, una respuesta que se arma sin el modelo, con reglas fijas. Es como tener una linterna en el cajón por si se va la luz.

Ah, y dos palabritas más. Una función es una receta con nombre: le das ingredientes y te devuelve un platillo. Y un diccionario es como una agenda: buscas un nombre y encuentras su dato.

## ¿Para qué lo usamos en NexuZ?

[PANTALLA: diagrama del flujo con el paso «LLM» resaltado, justo después de «K-means»]

¿En qué momento entra el LLM? Justo después de agrupar. NexuZ ya tiene los grupos de artículos, cada uno con su etiqueta de tres palabras y tres títulos de ejemplo. Se lo pasa al modelo y le pide dos cosas. Una: una pregunta corta para que tú elijas enfoque. Dos: una opción por grupo, con una consulta en inglés para buscar en OpenAlex. OpenAlex, por si no lo recuerdas, es un catálogo gratuito de artículos científicos, y una consulta son las palabras que escribirías en un buscador.

Y aquí van dos decisiones de diseño que quiero que te lleves.

[PANTALLA: texto grande «1 llamada por sesión»]

Primera: una sola llamada por sesión. Una sesión es una visita completa a la app. ¿Por qué una sola? Porque las esperas se sienten feas. Si el modelo se llamara en cada paso, la app parecería trabada. Preferí una llamada, en un solo momento, y con límite de tiempo.

[PANTALLA: texto grande «NexuZ filtra y acerca, no juzga»]

Segunda: el LLM no juzga. Solo ayuda a redactar la pregunta y las consultas. No decide qué artículo es bueno ni cuál debes leer. Recuerda la frase central: NexuZ filtra y acerca, no juzga. De hecho, se lo pido por escrito al modelo, ya lo vas a ver.

## El código, línea por línea

[PANTALLA: archivo v3/llm.py completo, líneas 1 a 7 resaltadas]

Vamos al código. Arriba hay tres importaciones. Importar es traer una herramienta que alguien más ya hizo, para no construirla desde cero. Traemos concurrent.futures, para el hilo aparte; json, para convertir texto en datos; y ollama, el puente hacia el modelo.

Luego dos datos fijos. Fijos quiere decir que no cambian mientras el programa corre. MODELOS es un diccionario, nuestra agenda, con dos apodos: «rápido» y «cuidadoso». Así el resto del código habla de «cuidadoso» y solo aquí decido cuál modelo es.

Y LIMITE vale 180: los segundos máximos que voy a esperar. El comentario dice que el modelo cuidadoso, con seis grupos, tardó más de dos minutos cuando lo probé. Sin un tope, alguien se quedaría esperando para siempre.

[PANTALLA: líneas 9 a 21, el esquema; colorear «pregunta» y «opciones»]

Ahora el esquema. Es el formulario que exijo. Dice que la respuesta es un objeto, o sea, algo con campos. Tiene dos: una pregunta, que es texto, y una lista de opciones. Cada opción es, a su vez, un objeto con dos campos de texto: «texto», lo que se lee en el botón, y «consulta_acotada», la consulta en inglés para OpenAlex. Al final dice «required»: son obligatorios. Ollama puede obligar al modelo a contestar con esta forma, según su documentación.

[PANTALLA: líneas 24 a 29, la función respaldo]

Pasamos al plan B. La función respaldo recibe los grupos y la consulta. Por cada grupo crea una opción: el texto es la etiqueta del grupo, y la consulta es tu consulta más esa etiqueta. Luego devuelve una pregunta fija: «¿Cuál de estos temas se acerca más a lo que buscas?», y algo muy importante, la marca generado_por_llm igual a False. Nada se hace pasar por inteligencia artificial. Es honesto.

[PANTALLA: líneas 32 a 35, la función valido]

La función valido es el guardia de la puerta. Revisa dos cosas: que haya tantas opciones como grupos, y que ninguna consulta venga vacía. ¿Por qué? Porque aunque el modelo conteste con un formulario perfecto, puede inventar cuatro opciones para seis grupos. Y una consulta vacía dejaría una opción sin nada que buscar. Un JSON bien formado no significa una respuesta útil.

[PANTALLA: líneas 38 a 46, el texto que se le manda al modelo]

Ahora la función principal, preguntar_enfoque. Primero arma el mensaje para el modelo. Hace una lista con un renglón por grupo: el número, la etiqueta y los primeros tres títulos. Y después redacta la instrucción: tu consulta, cómo se agruparon los artículos, que escriba una pregunta corta en español, exactamente tantas opciones como grupos, en el mismo orden, cada una con su consulta en inglés. Y la última frase: «No juzgues la calidad de los artículos». Ahí está nuestra regla central.

[PANTALLA: líneas 47 a 50, try y la revisión de modelos instalados]

Luego viene un try, que en inglés significa «intenta». Es como decirle al programa: «intenta esto, y si algo falla, salta al except», que es la parte de «por si acaso». Todo lo que toca a Ollama está dentro, porque puede fallar de mil maneras.

Primero pregunta qué modelos están instalados. Si el que quiero no está, devuelve el respaldo de inmediato. En mi demo, con un modelo que no existe, tardó una décima de segundo.

[PANTALLA: líneas 51 a 56, resaltar «ThreadPoolExecutor» y «timeout=LIMITE»]

Y ahora la parte bonita. Creo un ejecutor con un solo hilo: ese ayudante que trabaja aparte. Le encargo la llamada a Ollama, con el modelo, el esquema y think igual a False, para que no se ponga a razonar largo. Eso me da algo así como el comprobante de un pedido: todavía no tengo el resultado, pero el programa sigue y lo recojo después.

Luego pido el resultado, pero con timeout igual a LIMITE. Timeout es «tiempo agotado»: espero como máximo 180 segundos. Si llega a tiempo, convierto el texto en datos. Si no, Python levanta un error, o sea, avisa que algo salió mal, y salta al except. Una aclaración honesta: el hilo no se mata, solo dejamos de esperarlo. El modelo seguirá pensando solo, pero ya no nos estorba.

[PANTALLA: líneas 57 a 62, el except y el final]

En el except atrapo cualquier error: Ollama apagado, tiempo agotado, JSON roto. En cualquiera de los tres casos devuelvo el respaldo. Así nada del modelo puede tumbar la app.

Y si la respuesta llegó, todavía pasa por valido. Si no sirve, otra vez respaldo. Solo si todo salió bien, marco generado_por_llm como True y la devuelvo.

Fíjate qué sencillo es el camino: ¿está el modelo? Si no, respaldo. ¿Respondió a tiempo y legible? Si no, respaldo. ¿Es válida? Si no, respaldo. Tres puertas, un solo plan B.

## Pruébalo tú

[PANTALLA: terminal; escribir `.venv\Scripts\python.exe produccion\tutorial\ep08\demo.py` y mostrar la salida de salida.txt poco a poco]

Ahora lo corremos. Desde la raíz del proyecto, con el entorno virtual, ejecuto demo.py. Usa solo la caché de la consulta de geotermia, así que no gasta saldo de OpenAlex.

Primero muestra los seis grupos que le damos al LLM. Luego, el esquema. Luego el respaldo: seis opciones, una por grupo, con generado_por_llm en False.

En la validación ves cuatro casos. La respuesta completa da True. Si quito una opción, da False. Si dejo una consulta con espacios, False. Y sin opciones, False.

Después, un modelo que no existe: respaldo casi al instante. Y al final, la prueba con Ollama de verdad: pongo el límite en tres segundos y el modelo no alcanza a contestar. A los 3 segundos NexuZ ya devolvió el respaldo. Seis opciones para seis grupos. La app nunca se quedó colgada.

Y ese es el punto de todo el episodio: el demo funciona incluso cuando Ollama tarda.

## Resumen

[PANTALLA: lista de viñetas que aparecen una a una]

Repasemos. Un LLM predice texto y puede sugerir; Ollama lo corre en tu computadora. NexuZ le hace una sola llamada por sesión, para que las esperas no arruinen la experiencia. El LLM no juzga artículos: solo redacta una pregunta de enfoque y consultas acotadas. Pedimos la respuesta en JSON con un esquema, para poder revisarla. La llamada corre en un hilo aparte, con límite de 180 segundos. Y si el modelo no está, tarda, se rompe o responde mal, entra el respaldo, marcado como generado_por_llm igual a False.

## Ejercicio y despedida

[PANTALLA: el ejercicio escrito; resaltar la línea 35 de llm.py]

Te dejo un ejercicio sencillo. Abre v3/llm.py y busca la función valido. Imagina que el modelo devuelve cinco opciones pero tú tienes seis grupos. Sin correr nada, escribe qué devolvería valido y qué haría después preguntar_enfoque. Luego compruébalo en la sección cuatro del demo.

Una pista: mira la línea 35. Son dos condiciones unidas por «and». La primera compara cuántas opciones hay con cuántos grupos.

[PANTALLA: enlace al archivo en GitHub: github.com/zeus0-3/nexuz, carpeta v3]

El archivo lo encuentras en el repositorio, en la carpeta v3. En el siguiente episodio ya tenemos la pregunta de enfoque; ahora toca aprender de lo que tú vayas eligiendo, con un truco llamado Rocchio.

Gracias por acompañarme. Nos vemos pronto.

[PANTALLA: cortinilla de cierre con el logotipo de NexuZ]

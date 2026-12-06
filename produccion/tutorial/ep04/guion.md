# Guion del episodio 04: Caché, saldo agotado (429) y varias fuentes

Duración estimada: 10–12 minutos. Voz cálida, primera persona, sin prisa.

## Cortinilla

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 04 --cache-fuentes»]

## Bienvenida (≈1 min)

Hola, qué gusto tenerte de vuelta. Soy Zeus y este es el episodio cuatro de «NexuZ desde cero».

[PANTALLA: portada del episodio, título «Caché, saldo agotado (429) y varias fuentes»]

En el episodio anterior le preguntamos a OpenAlex y nos regresó una lista de trabajos científicos. Fue emocionante, ¿verdad? Pero hay un detalle práctico: cada pregunta gasta un poquito de saldo. El saldo es la cantidad de preguntas que OpenAlex nos deja hacer cada día, igual que los datos de un plan de celular. Hoy vamos a aprender a cuidarlo. Y te prometo algo: no necesitas saber programar. Vamos paso a paso y yo voy contigo.

## ¿Qué es una caché? (≈2 min)

[PANTALLA: dibujo de un refrigerador con un papelito pegado: papelito genérico (ilustrativo)]

Imagina que cada vez que quieres saber algo tienes que salir a la tienda a preguntar. Qué flojera, ¿no? Mejor lo anotas en un papelito y lo pegas en el refri. La próxima vez, solo lo lees. Ese papelito es una caché: un lugar donde guardas lo que ya fuiste a buscar.

[PANTALLA: carpeta datos/cache con archivos de nombres largos]

En NexuZ, la caché es una carpeta con un archivo por cada pregunta que ya hicimos. Y aquí viene una duda natural: ¿cómo le ponemos nombre a cada archivo? Usamos una huella digital del texto de la pregunta. Se llama hash SHA-1, y siempre son cuarenta letras y números. La misma pregunta da siempre la misma huella. Si cambias una sola coma, la huella cambia completa. Así encontramos la respuesta justa sin confundirla con otra.

[PANTALLA: resaltar «f111664e…bdfe» de salida.txt]

También tenemos una bitácora: un cuaderno donde anotamos la fecha, la fuente, la consulta, cuántos resultados hubo y si salió bien. Esa idea la tomé de Polaris, un trabajo relacionado que me gustó mucho, porque permite repetir y revisar una búsqueda.

Y falta el número 429. Un servidor es una computadora lejana que nos contesta por internet, y OpenAlex es uno. Los servidores avisan cómo les fue con un número: el 200 es «todo bien» y el 429 es «ya se acabó tu cuota de hoy».

## ¿Para qué lo usamos en NexuZ? (≈1 min)

[PANTALLA: diagrama del flujo con el paso «Búsqueda en OpenAlex» resaltado]

Esto vive en el primer paso del flujo, la búsqueda. Si cada vez empezáramos de cero, se nos acabaría el saldo muy rápido. Con la caché, repetir una pregunta es instantáneo y gratis. Con el aviso de saldo agotado, la app te explica qué pasó en vez de romperse. Y con las fuentes extra, que son otros catálogos de libros y revistas, podemos ampliar la búsqueda. Vienen apagadas por defecto: NexuZ filtra y acerca, no juzga, y no te carga con fuentes que no pediste.

## El código, línea por línea (≈5 min)

[PANTALLA: editor con v3/fuentes/__init__.py; el recorrido de código resalta cada bloque]

Antes de empezar, un consejo: no intentes entender cada palabra. Fíjate en la idea de cada bloque; los detalles están en el libro. Abrimos el archivo fuentes, punto, init. Arriba están los import: son como sacar los utensilios del cajón antes de cocinar. csv para la bitácora, hashlib para la huella, json para guardar datos como texto, datetime para la hora y httpx para salir a internet.

[PANTALLA: resaltar líneas 12–16]

Luego una línea que dice dónde vive la bitácora: datos, registro punto csv. Y después inventamos nuestro propio aviso de error, que se llama SinSaldo. ¿Para qué? Para reconocerlo por su nombre y tratarlo distinto de otros fallos, igual que distingues el timbre de tu casa del de tu celular.

[PANTALLA: resaltar la función anotar, líneas 19–27]

La función anotar escribe un renglón en la bitácora. Primero revisa si el archivo todavía no existe; si es nuevo, escribe los títulos de las columnas. Luego abre el archivo en modo «agregar», que significa añadir al final sin borrar lo anterior, y escribe fecha, fuente, consulta, total y estado.

[PANTALLA: resaltar la función pedir, línea 30, y luego línea 32]

Ahora la estrella: la función pedir. Una función es una receta con nombre, y esta es la receta para pedir datos con caché. La línea treinta y dos arma la huella. Mete el nombre de la fuente, la dirección y los parámetros en una lista. Luego la convierte a texto y calcula su SHA-1. Fíjate en un detalle importante: la clave secreta se deja fuera a propósito. Así la huella es la misma aunque cambies de clave, y la clave nunca queda escrita en un nombre de archivo.

[PANTALLA: resaltar líneas 33–35]

Con la huella armamos la ruta y preguntamos: ¿ya existe este archivo? Si sí, lo leemos y terminamos. Sin internet, sin gastar saldo.

[PANTALLA: resaltar línea 36]

Si no existe, entonces sí salimos a internet. Esa línea es la única que gasta cuota.

[PANTALLA: resaltar líneas 37–39]

Y si el servidor contesta 429, anotamos «sin saldo» en la bitácora. Después lanzamos nuestro error SinSaldo con un mensaje amable. «Lanzar» un error es levantar la mano y avisar que algo salió mal. No reintentamos: si ya se acabó el saldo, insistir no sirve de nada.

[PANTALLA: resaltar líneas 40–47]

Si todo salió bien, convertimos la respuesta a datos y calculamos el total. Lo anotamos con estado «ok». Y solo si la respuesta no está vacía, la guardamos en la caché. ¿Por qué no guardar las vacías? Porque si hoy llega vacía por un tropiezo, mañana seguiríamos leyendo ese vacío en vez de volver a preguntar.

[PANTALLA: abrir v3/sesion.py, resaltar la función buscar, líneas 14–24]

Ahora vamos a sesion, punto py, a la función buscar. Primero buscamos en OpenAlex; ahí es donde trabaja la caché. Después hay un ciclo sobre las fuentes extra; un ciclo es repetir lo mismo para cada elemento de una lista. Si la lista está vacía, que es lo normal, no pasa nada. Si tú encendiste alguna, por ejemplo DOAB, el código la busca por su nombre con getattr, que es como decir «tráeme del cajón lo que tenga esta etiqueta». Luego suma sus resultados a los de OpenAlex.

[PANTALLA: resaltar líneas 20–23, el try y el except]

Fíjate en el try y el except. Dicen: «intenta esto; si algo sale mal, no te rindas, anota un aviso». Así, si una fuente se cae, las demás siguen y el usuario recibe un aviso claro en vez de un error feo.

## Pruébalo tú (≈2 min)

[PANTALLA: terminal en la carpeta NexuZ]

Vamos a correrlo. La terminal es una ventana donde le escribes órdenes a la computadora con texto; no te asustes, solo copia y pega. Escribo: punto venv, Scripts, python punto exe, producción, tutorial, ep04, demo punto py.

[PANTALLA: salida.txt completa, resaltando cada sección]

En la primera sección vemos la huella y que el archivo existe en la caché. En la segunda, buscamos con caché: cien registros y cero llamadas a internet. En la tercera preguntamos algo que no está guardado y el internet falso responde 429: aparece nuestro error SinSaldo y la bitácora anota «sin_saldo». En la cuarta, una fuente extra falla, pero los cien registros de OpenAlex llegan igual, con un aviso.

## Resumen y ejercicio (≈1 min)

[PANTALLA: lista de viñetas del Resumen]

Resumamos: la caché guarda lo ya pedido; el nombre de cada archivo es una huella SHA-1; la bitácora anota cada salida a internet; el 429 significa cuota agotada y no se reintenta; y las fuentes extra están apagadas por defecto y, si una falla, las demás siguen.

[PANTALLA: texto del Ejercicio]

Para practicar, cambia la consulta del demo por la de energía eólica en México y corre otra vez. Verás que el hash cambia, pero no gastas saldo. La pista está en el libro.

## Despedida

Gracias por acompañarme. En el siguiente episodio empezamos con la parte de inteligencia: limpiar texto y calcular TF-IDF. Nos vemos pronto.

[PANTALLA: tarjeta final con enlace al libro y al repositorio]

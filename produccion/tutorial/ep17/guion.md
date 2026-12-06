# Guion del episodio 17: Evaluar con honestidad: P@10, nDCG@10 y el clasificador

Duración estimada: 10–11 minutos a ritmo tranquilo. Voz cálida, primera persona. Los textos entre [PANTALLA: …] son indicaciones para la edición, no se leen.

## 0. Cortinilla

[PANTALLA: cortinilla de terminal con el texto «$ nexuz episodio 17 --evaluar»]

## 1. Bienvenida (≈ 1 min)

Hola, qué gusto tenerte otra vez por aquí. En el episodio anterior aprendimos a exportar tu lista de lectura en tres formatos, para que te lleves tu trabajo a otra herramienta.

[PANTALLA: portada del episodio 16, con el recuadro de los tres formatos .md, .bib y .ris]

Hoy toca una pregunta incómoda, pero importante: ¿cómo sé que NexuZ de verdad ayuda? No me basta con que se vea bonito. Quiero medirlo, y quiero medirlo sin hacerme trampa. Es como cuando pruebas una receta nueva: no le preguntas a quien la cocinó si quedó rica, se la das a alguien más.

[PANTALLA: título «Evaluar con honestidad: P@10, nDCG@10 y el clasificador»]

Vamos a ver tres cosas. Primero, dos números con nombre raro: P@10 y nDCG@10. Segundo, una idea que se llama «pozo ciego». Y tercero, un clasificador, que es un programa que aprende a separar lo que sirve de lo que no, y que comparamos contra uno «tonto». Quédate tranquila, quédate tranquilo: voy a ir despacio y todos los ejemplos de hoy son pequeños, hechos a mano. Cada palabra rara te la explico cuando aparece.

Un aviso antes de empezar, y es de honestidad también: los resultados reales de la evaluación todavía no existen. Las personas que van a calificar aún no terminan. Así que los números que vas a ver hoy son de juguete, inventados a propósito para aprender cómo funciona. Cuando haya resultados de verdad, van a ir en el informe.

[PANTALLA: recuadro «Aviso: números de juguete, no son resultados», con el marcador [RESULTADOS PENDIENTES]]

## 2. ¿Qué es evaluar? (≈ 3 min)

Empecemos por lo básico. Evaluar un buscador es compararlo con la opinión de una persona. Imagina que le pides a tres amigos que te recomienden películas, y cada uno te da una lista de diez. Para saber quién recomienda mejor, no les crees a ellos: ves cuántas películas de esas te gustaron. Eso es evaluar. Aquí los tres amigos son tres formas de ordenar artículos científicos, y la persona que opina es quien califica.

Para convertir eso en números, necesitamos tres ideas.

La primera: «relevante». Relevante quiere decir «me sirve para mi pregunta». La persona que califica lo marca con un uno si sí le sirve, y con un cero si no.

[PANTALLA: dos botones «Sí me sirve» y «No», con un 1 y un 0 encima]

La segunda: P@10, que se lee «precisión en diez». El «arroba diez» solo significa que miramos los primeros diez. Es muy sencillo: de esos diez resultados, ¿cuántos son relevantes? Si cuatro de diez sirven, P@10 vale cuatro entre diez, o sea cero punto cuatro.

[PANTALLA: diez cuadritos en fila, cuatro pintados; abajo «P@10 = 4/10 = 0.4»]

Pero fíjate en un detalle: a P@10 le da igual si los buenos están en el lugar uno o en el lugar diez. Y a ti no te da igual, ¿verdad? Quieres lo bueno arriba.

Ahí entra la tercera idea: nDCG@10. Suena complicado, pero la idea es sencilla: es de descuento. Imagina una propina que se encoge mientras más abajo aparece el resultado. Un acierto en el lugar uno vale un punto completo. En el lugar dos vale cero punto seis tres. En el tres, cero punto cinco. Y así va bajando. No te preocupes por de dónde salen esos números: salen de una fórmula con un logaritmo, y la computadora la calcula por nosotros. Lo que importa es que bajan. Después sumas los puntos de los relevantes y los divides entre lo que sumaría el mejor orden posible. Por eso el número va de cero a uno, y uno es el orden perfecto.

[PANTALLA: tabla de descuentos por lugar: 1.000, 0.631, 0.500, 0.431, 0.387, 0.356, 0.333…]

Vamos con un ejemplo hecho a mano. Hay tres artículos relevantes. El sistema A los pone en los lugares uno, dos y tres. El sistema B los pone en los lugares dos, cuatro y siete. Los dos tienen P@10 de cero punto tres, porque los tres relevantes están dentro de los primeros diez. Pero el A saca nDCG de uno, y el B saca cero punto seis cinco cinco.

[PANTALLA: tabla A y B con lugares de los relevantes, P@10 = 0.3 para ambos, nDCG@10 = 1.000 y 0.655]

P@10 no vio la diferencia; nDCG@10 sí. Por eso usamos los dos.

## 3. El pozo ciego (≈ 1.5 min)

Ahora, la parte que más me importa: el pozo ciego. ¿Has estado en una cata a ciegas de café? No te dicen la marca, para que no te influya. Aquí hacemos lo mismo.

Tomamos los diez primeros de los tres sistemas que comparamos: palabras clave, el orden de OpenAlex (que es el catálogo gratuito de artículos donde NexuZ busca) y NexuZ. Quitamos los repetidos y los revolvemos. Luego se los damos a la persona sin decirle cuál sistema trajo cuál. Se llama pozo porque es un montón común donde cae todo.

[PANTALLA: tres columnas de tarjetas que se mezclan en un solo montón sin etiquetas]

Así nadie favorece a NexuZ sin darse cuenta, ni siquiera yo, que lo construí.

## 4. ¿Para qué lo usamos en NexuZ? (≈ 1 min)

Esta pieza no está en el flujo diario de la app. Es el paso con el que demostramos que el flujo sirve. Usamos solo la ronda uno, que es la primera vez que ves tarjetas, antes de que la app aprenda de tus respuestas. Es la ronda a ciegas, y así la prueba es justa.

[PANTALLA: diagrama del flujo completo con el paso «Evaluar» resaltado al final]

Y recuerda nuestra frase de siempre: NexuZ filtra y acerca, no juzga. Aquí medimos si el orden pone arriba lo que la persona considera útil para su pregunta. No medimos si un artículo es bueno o malo.

## 5. El código, línea por línea (≈ 3.5 min)

Son cuatro archivos. Te los recorro rápido, sin que tengas que memorizar nada, porque cada línea está explicada en el libro. Si algo se te pasa, ahí lo puedes leer con calma.

[PANTALLA: pasos/paso6_metricas.py, motor de recorrido de código]

Primero, el paso seis. Arriba están las importaciones, que son las herramientas que traemos de otras bibliotecas para no escribirlas desde cero. Traemos random, para revolver. Traemos pandas, para armar tablas. Y traemos ndcg_score de scikit-learn, que ya trae la fórmula del nDCG. No la reinventamos.

La función «ordenes» fabrica los tres sistemas. Palabras clave ordena por cuántas palabras de tu consulta tiene cada artículo, como si buscaras con Control F. OpenAlex deja el orden original. Y NexuZ ordena por similitud con TF-IDF, lo que vimos en el episodio cinco.

[PANTALLA: líneas 14 a 21 resaltadas]

La función «guardar pozo» hace la cata a ciegas: junta los primeros diez de cada sistema, sin repetir, los revuelve con una semilla, el cuarenta y dos, para que siempre salga igual, y los guarda en un CSV, que es una tabla simple que también se abre en Excel, con la columna «relevante» vacía. Y fíjate en esto: si el archivo ya existe, no lo toca. Así nunca pierdes etiquetas.

[PANTALLA: líneas 24 a 37, con el candado sobre el «if ruta.exists()»]

Después, «p en diez» es una sola línea que suma los unos de los primeros diez y divide entre diez. Lo que nadie etiquetó cuenta como cero.

Y «ndcg en diez» prepara dos listas: la verdad, con los unos y ceros de la persona, y un puntaje, donde el primero recibe el valor más alto. Se las entrega a ndcg_score y regresa un número entre cero y uno.

[PANTALLA: líneas 51 a 63]

Ahora el paso siete, el clasificador. Con los unos y ceros se entrena un modelo, y entrenar solo quiere decir que el programa aprende de los ejemplos. Usamos TF-IDF, que convierte el texto en números y que vimos en el episodio cinco, más una regresión logística, que es la parte que decide si algo es relevante o no. Lo probamos con validación cruzada. Eso es partir los ejemplos en cortes, entrenar con unos y examinar con el que quedó fuera. Es como un examen sorpresa con preguntas que no estudió.

[PANTALLA: paso7_clasificador.py, líneas 26 a 31 resaltadas]

Lo comparamos contra un clasificador tonto, que siempre contesta la clase más común. Es el alumno que en un examen de falso o verdadero pone siempre lo mismo. Si nuestro modelo no le gana, no aprendió nada. Al final guardamos el modelo y sacamos las palabras que más empujan hacia relevante y hacia no relevante.

Luego, evaluacion pozos punto py arma el pozo de cada uno de los cinco temas y genera la página «calificar»: título, resumen, enlace y dos botones, Sí me sirve y No. Se abre con doble clic, sin internet. Fíjate que a la página le quitamos los órdenes: por eso es ciega.

[PANTALLA: pozos.py líneas 29 a 34, y captura de la página calificar con los dos botones]

Y evaluacion metricas punto py junta las respuestas, mide a los tres sistemas y entrena el clasificador. Eso sí, solo si hay al menos diez etiquetas y tres de cada clase, es decir, tres unos y tres ceros. Con menos ejemplos, el clasificador no tendría de dónde aprender.

[PANTALLA: metricas.py líneas 22 a 32 y 66 a 70]

## 6. Pruébalo tú (≈ 1.5 min)

Ahora tu turno. En el repositorio hay un demo corto, sin internet, que usa datos de juguete y no toca tus etiquetas ni tu modelo real. Desde la raíz del repositorio, escribes: punto venv, Scripts, python punto exe, y la ruta del demo.

[PANTALLA: terminal corriendo el demo; mostrar la salida de salida.txt, secciones 2, 2b y 6]

Mira la sección dos: los tres sistemas empatan con P@10 de cero punto cuatro, pero el nDCG los distingue. En la dos be sale la tabla que hicimos a mano: uno contra cero punto seis cinco cinco. Y en la sección seis, el tonto saca promedios bajos y con mucha variación, porque son solo doce ejemplos. Nuestro clasificador saca uno, que es la calificación perfecta. Pero eso pasa porque mis textos de juguete están muy separados unos de otros. Con artículos reales no esperes eso.

## 7. Resumen y ejercicio (≈ 1 min)

Repasemos. P@10 es la fracción de buenos en los primeros diez. nDCG@10 premia los aciertos de arriba. El pozo ciego mezcla los tres sistemas para calificar sin saber quién trajo qué. Y el clasificador se compara siempre contra uno tonto. Todavía no hay resultados reales, y cuando los haya, los verás en el informe.

[PANTALLA: viñetas del resumen, una a una]

Tu ejercicio: abre el demo, en la sección dos be, y cambia la lista B para que los tres relevantes queden en los lugares uno, dos y diez. Antes de correrlo, adivina: ¿cambiará P@10? ¿El nDCG será mayor o menor que uno? Pista: la lista se lee de izquierda a derecha, de mejor a peor.

Gracias por acompañarme. En el siguiente episodio vamos a publicar todo. Nos vemos.

[PANTALLA: enlace al repositorio y licencias: código GPL-3.0, contenidos CC BY-SA 4.0, © 2026 Zeus Neory López Flores]

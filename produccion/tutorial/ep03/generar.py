r"""Genera explicaciones.json y ep03-openalex.qmd (bloques de código con anotaciones) leyendo los archivos reales.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep03\generar.py"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).resolve().parent
A1, A2 = "pasos/paso1_buscar.py", "v3/fuentes/openalex.py"

# (línea): (qué hace, para qué sirve, resultado)
P1 = {
 1: ("Es un comentario largo (docstring) que describe el archivo.", "Para que cualquiera sepa de un vistazo qué hace.", "Python no ejecuta nada aquí; es solo una nota."),
 2: ("Trae la herramienta hashlib, que convierte texto en una huella de letras y números.", "La usaremos para ponerle nombre a cada búsqueda guardada.", "Queda disponible el nombre hashlib."),
 3: ("Trae la herramienta json, que lee y escribe el formato JSON.", "OpenAlex responde en JSON y nosotros guardamos en JSON.", "Queda disponible el nombre json."),
 4: ("Trae os, que habla con el sistema operativo.", "Para leer variables de entorno, como nuestra clave.", "Queda disponible el nombre os."),
 5: ("De la biblioteca datetime trae solo date (fecha).", "Para anotar el día en que se hizo la búsqueda.", "Queda disponible date."),
 7: ("Trae httpx, la biblioteca que hace peticiones por internet.", "Es la que le «toca la puerta» a OpenAlex.", "Queda disponible httpx."),
 8: ("De python-dotenv trae load_dotenv, que lee un archivo llamado .env.", "Para guardar la clave fuera del código.", "Queda disponible load_dotenv."),
 10: ("Trae RAIZ, la ruta de la carpeta principal de NexuZ, desde pasos/__init__.py.", "Para armar rutas sin escribirlas a mano.", "Queda disponible RAIZ."),
 12: ("Ejecuta load_dotenv sobre el archivo .env de la raíz.", "Para que Python conozca las claves guardadas ahí.", "Las variables del .env quedan disponibles; si no existe el archivo, no pasa nada."),
 13: ("Lee la variable OPENALEX_API_KEY; si no existe, usa texto vacío.", "La clave es opcional; según el comentario del código, sin ella hay 0.10 USD diarios por red.", "CLAVE vale tu clave o una cadena vacía."),
 14: ("Define la carpeta datos/cache dentro de la raíz (el / une rutas).", "Ahí guardaremos cada búsqueda para no repetirla.", "CACHE es una ruta."),
 15: ("Guarda la dirección web de OpenAlex para obras (works).", "Es el único lugar al que preguntamos.", "URL vale https://api.openalex.org/works."),
 16: ("Guarda en un texto los campos que queremos recibir, separados por comas.", "Pedir solo lo necesario hace la respuesta más ligera.", "CAMPOS es un texto con ocho nombres de campo."),
 19: ("Define la función reconstruir_resumen, que recibe un índice.", "Agrupa los pasos para rearmar un resumen.", "Todavía no corre; queda lista para usarse."),
 20: ("Docstring: explica que OpenAlex manda cada palabra con sus posiciones.", "Para entender por qué hace falta reconstruir.", "Es solo una nota."),
 21: ("Si el índice está vacío o no existe, regresa un texto vacío.", "Hay obras sin resumen; así no truena el programa.", "Devuelve \"\" y la función termina."),
 22: ("Regresa una cadena vacía.", "Es la respuesta para el caso sin resumen.", "El resultado es \"\"."),
 23: ("Recorre cada palabra y cada una de sus posiciones y arma pares (posición, palabra).", "Así cada palabra queda con su lugar en el texto.", "Una lista de pares, uno por cada aparición de cada palabra."),
 24: ("Ordena los pares por posición y une las palabras con espacios.", "Con las palabras en orden, el texto vuelve a leerse normal.", "Devuelve el resumen completo como una sola frase."),
 27: ("Define la función convertir, que recibe una obra y su posición.", "Para quedarnos solo con lo que NexuZ usa.", "Queda lista para usarse."),
 28: ("Docstring: dice que deja solo los campos que usa NexuZ.", "Documentar la intención de la función.", "Es solo una nota."),
 29: ("Toma primary_location de la obra; si falta, usa un diccionario vacío.", "Ahí viene la revista y el enlace; no siempre existe.", "lugar es un diccionario (quizá vacío)."),
 30: ("De lugar toma source (la revista); si falta, usa uno vacío.", "Para después pedir el nombre de la revista sin errores.", "revista es un diccionario (quizá vacío)."),
 31: ("Toma el DOI, le quita el prefijo https://doi.org/ y lo pasa a minúsculas.", "Un mismo DOI debe verse igual siempre.", "doi queda como 10.xxxx/… o vacío."),
 32: ("Empieza a construir el diccionario que devolvemos.", "Es el registro limpio del artículo.", "Se abre el diccionario."),
 33: ("Guarda el identificador de OpenAlex.", "Es la identidad única del artículo.", "Llave openalex_id."),
 34: ("Guarda el DOI limpio.", "Sirve para citar y para detectar repetidos.", "Llave doi."),
 35: ("Guarda el título (o vacío si falta).", "Es lo que verá la persona en la tarjeta.", "Llave titulo."),
 36: ("Toma el nombre de los primeros 10 autores.", "Limita la lista para no cargar de más.", "Llave autores: una lista de nombres."),
 37: ("Guarda el año de publicación.", "Sirve para filtrar y ordenar por fecha.", "Llave anio."),
 38: ("Guarda el nombre de la revista.", "Dice dónde se publicó.", "Llave fuente (puede ser None)."),
 39: ("Guarda el idioma.", "Para filtrar por idioma más adelante.", "Llave idioma, por ejemplo en."),
 40: ("Elige la página del artículo; si no hay, usa el DOI; y si tampoco, el id de OpenAlex.", "Siempre debe haber un enlace para abrir.", "Llave enlace."),
 41: ("Llama a reconstruir_resumen con el índice invertido.", "Convierte el formato raro en texto legible.", "Llave resumen con el texto."),
 42: ("Guarda en qué lugar llegó el artículo.", "Servirá para comparar con el orden de OpenAlex.", "Llave posicion_openalex (1 es el primero)."),
 43: ("Cierra el diccionario.", "Termina el registro.", "La función devuelve el registro limpio."),
 46: ("Define buscar, con consulta y n (por defecto 300).", "Es la función principal del archivo.", "Queda lista para usarse."),
 47: ("Docstring: trae hasta n artículos con resumen, de 100 en 100, o lee la caché.", "Documentar qué promete la función.", "Es solo una nota."),
 48: ("Mezcla consulta y n en un texto y saca su huella SHA-1.", "Dos búsquedas iguales dan el mismo nombre de archivo.", "nombre es una cadena de 40 caracteres."),
 49: ("Arma la ruta del archivo en la caché con ese nombre.", "Para saber dónde buscar y dónde guardar.", "ruta apunta a un archivo .json."),
 50: ("Pregunta si ese archivo ya existe.", "Si existe, ya hicimos esta búsqueda.", "Verdadero o falso."),
 51: ("Lee el archivo, lo convierte de JSON a datos de Python y devuelve los registros.", "Evita volver a pagar la misma búsqueda.", "Regresa la lista guardada y termina la función."),
 53: ("Crea una lista vacía.", "Aquí iremos juntando artículos.", "registros es []."),
 54: ("Repite una vez por página: n // 100 páginas, contando desde 1.", "El código pide las páginas de 100 en 100.", "Con n=300, pagina vale 1, 2 y 3."),
 55: ("Empieza el diccionario de parámetros: consulta y filtro has_abstract:true.", "Pedimos solo obras que tengan resumen.", "Se abre el diccionario."),
 56: ("Agrega artículos por página, número de página y campos a recibir.", "Dice qué porción queremos y qué datos.", "Se completa parametros."),
 57: ("Si hay clave, entra al siguiente paso.", "La clave es opcional.", "Verdadero solo si CLAVE no está vacía."),
 58: ("Agrega la clave a los parámetros.", "Para que OpenAlex nos identifique.", "parametros incluye api_key."),
 59: ("Hace la petición GET a la URL con los parámetros, esperando 30 segundos como máximo.", "Es la pregunta real a OpenAlex.", "respuesta contiene el código de estado y el cuerpo."),
 60: ("Revisa si el código de estado es distinto de 200 (200 significa «todo bien»).", "Detectar fallas a tiempo.", "Verdadero si algo salió mal."),
 61: ("Detiene el programa con un mensaje que incluye el código recibido.", "Para no seguir con datos incompletos.", "El programa termina mostrando el mensaje."),
 62: ("Completa el mensaje: si es 429, se acabó el saldo del día.", "Explica la causa más probable.", "Parte del texto de error."),
 63: ("Convierte la respuesta de JSON a Python y toma la lista results.", "Ahí vienen los artículos.", "obras es una lista de hasta 100."),
 64: ("Guarda cuántos registros llevamos.", "Para numerar bien la posición en la página siguiente.", "inicio es un número."),
 65: ("Convierte cada obra con convertir y las suma a registros, numerando desde inicio + 1.", "Mantiene la posición global de OpenAlex.", "registros crece con los artículos limpios."),
 66: ("Si llegaron menos de 100 obras, ya no hay más páginas.", "Evitar peticiones inútiles.", "Verdadero en la última página."),
 67: ("Sale del ciclo for.", "Cortar cuando se acabaron los resultados.", "El programa pasa a guardar."),
 69: ("Crea la carpeta de caché si no existe.", "Para poder guardar el archivo.", "La carpeta existe."),
 70: ("Arma un diccionario con consulta, fecha de hoy y registros.", "Guardar también cuándo y qué se buscó.", "guardado listo para escribirse."),
 71: ("Convierte guardado a JSON con acentos y lo escribe en el archivo.", "La próxima vez se leerá de aquí.", "Se crea el archivo en datos/cache."),
 72: ("Devuelve la lista de registros.", "Es la respuesta de la función.", "Quien llamó recibe los artículos."),
}
O = {
 1: ("Docstring: dice que OpenAlex es la fuente principal.", "Documentar el archivo.", "Solo una nota."),
 2: ("Importa CLAVE, URL y reconstruir_resumen del paso 1.", "Reusar, no copiar código.", "Quedan disponibles esos tres nombres."),
 4: ("Importa pedir del módulo vecino (v3/fuentes/__init__.py).", "pedir hace la petición con caché y registro.", "Queda disponible pedir."),
 6: ("Define los campos que pedimos, ahora con type y open_access.", "Saber el tipo de obra y si es de acceso abierto.", "CAMPOS es un texto."),
 7: ("Diccionario que traduce palabras de la interfaz a tipos de OpenAlex.", "La persona elige «artículo»; OpenAlex entiende article|review.", "TIPOS['articulo'] vale article|review."),
 10: ("Define armar_filtro, que recibe un diccionario f.", "Convierte lo elegido en el texto de filtro.", "Queda lista para usarse."),
 11: ("Docstring: a los libros no se les exige resumen.", "Muchos libros no lo traen.", "Solo una nota."),
 12: ("Empieza la lista de partes: vacía para libros, con has_abstract:true para lo demás.", "Pedir resumen salvo en libros.", "partes es una lista."),
 13: ("Si se indicó año inicial, entra.", "Filtro opcional por fecha.", "Verdadero si existe desde."),
 14: ("Agrega from_publication_date con el 1 de enero de ese año.", "Fecha de inicio.", "partes crece una pieza."),
 15: ("Si se indicó año final, entra.", "Filtro opcional.", "Verdadero si existe hasta."),
 16: ("Agrega to_publication_date con el 31 de diciembre de ese año.", "Fecha de fin.", "partes crece una pieza."),
 17: ("Si se indicó idioma, entra.", "Filtro opcional.", "Verdadero si existe idioma."),
 18: ("Agrega language:<idioma>.", "Limitar al idioma elegido.", "partes crece una pieza."),
 19: ("Si se indicó país, entra.", "Filtro opcional.", "Verdadero si existe pais."),
 20: ("Agrega el filtro por país de las instituciones de los autores.", "Limitar por país.", "partes crece una pieza."),
 21: ("Si se pidió solo acceso abierto, entra.", "Filtro opcional.", "Verdadero si abierto está activo."),
 22: ("Agrega open_access.is_oa:true.", "Solo obras de acceso abierto.", "partes crece una pieza."),
 23: ("Busca el tipo en TIPOS; si no hay, usa tipo_intencion.", "Manda el tipo elegido por la persona.", "tipo es un texto o None."),
 24: ("Si hay tipo, entra.", "Solo filtrar si hay algo.", "Verdadero con tipo."),
 25: ("Agrega type:<tipo>.", "Limitar al tipo de obra.", "partes crece una pieza."),
 26: ("Une todas las partes con comas.", "Así lo espera OpenAlex.", "Devuelve, por ejemplo, has_abstract:true,type:article|review."),
 29: ("Define convertir, igual que en el paso 1 pero con más campos.", "Dejar registros con las mismas llaves.", "Queda lista."),
 30: ("Toma primary_location, o un diccionario vacío.", "Evitar errores si falta.", "lugar es un diccionario."),
 31: ("Limpia el DOI: sin prefijo y en minúsculas.", "DOI uniforme.", "doi es texto."),
 32: ("Abre el diccionario que se devuelve.", "Registro limpio.", "Se abre."),
 33: ("Guarda id, DOI y título en una línea.", "Datos básicos.", "Llaves openalex_id, doi y titulo."),
 34: ("Guarda hasta 10 autores.", "Limitar la lista.", "Llave autores."),
 35: ("Guarda el año y el nombre de la revista.", "Contexto de publicación.", "Llaves anio y fuente."),
 36: ("Guarda el idioma.", "Filtrar por idioma.", "Llave idioma."),
 37: ("Elige el enlace: página, DOI o id.", "Siempre tener enlace.", "Llave enlace."),
 38: ("Reconstruye el resumen.", "Texto legible.", "Llave resumen."),
 39: ("Guarda el tipo y si es de acceso abierto (True/False).", "Marcar acceso abierto.", "Llaves tipo y acceso_abierto."),
 40: ("Guarda la posición en OpenAlex y la procedencia «openalex».", "Saber de qué fuente vino.", "Llaves posicion_openalex y procedencia."),
 41: ("Cierra el diccionario.", "Fin del registro.", "Devuelve el registro."),
 44: ("Define buscar con consulta, filtros y n (100 por defecto).", "Función que usa el resto de NexuZ.", "Queda lista."),
 45: ("Empieza los parámetros: consulta y filtro armado.", "Lo que preguntamos.", "Se abre parametros."),
 46: ("Agrega cuántos resultados por página y los campos.", "Pedir lo justo.", "parametros completo."),
 47: ("Si hay orden pedido, entra.", "Orden opcional.", "Verdadero si filtros trae sort."),
 48: ("Agrega sort a los parámetros.", "OpenAlex ordena por ese criterio.", "parametros incluye sort."),
 49: ("Llama a pedir: petición con caché; la clave va aparte.", "La clave no debe entrar en la huella de la caché.", "datos es la respuesta ya en Python."),
 50: ("Convierte cada obra con convertir, numerando desde 1.", "Lista limpia.", "Devuelve la lista de registros (vacía si no hubo)."),
}

BLOQUES = [
 (A1, "Importar las herramientas", 1, 5, "pie1"), (A1, "Traer ayudantes y leer la clave", 7, 10, None),
 (A1, "Configuración: clave, caché y dirección", 12, 16, None),
 (A1, "Reconstruir el resumen", 19, 24, None), (A1, "Convertir una obra a nuestro formato", 27, 43, None),
 (A1, "buscar: primero la caché", 46, 51, None), (A1, "buscar: pedir a OpenAlex página por página", 53, 67, None),
 (A1, "buscar: guardar y devolver", 69, 72, None),
 (A2, "Importar y configurar", 1, 7, None), (A2, "armar_filtro: los filtros", 10, 26, None),
 (A2, "convertir con más campos", 29, 41, None), (A2, "buscar: preguntar con caché", 44, 50, None),
]
TABLAS = {A1: P1, A2: O}
lineas = {a: (RAIZ / a).read_text(encoding="utf-8").split("\n") for a in (A1, A2)}

def bloque_json(arch, tit, d, h):
    pasos = []
    for n in range(d, h + 1):
        if n in TABLAS[arch]:
            q, p, r = TABLAS[arch][n]
            pasos.append({"linea": n, "codigo": lineas[arch][n - 1], "que_hace": q, "para_que": p, "resultado": r})
    return {"titulo": tit, "archivo": arch, "desde": d, "hasta": h, "pasos": pasos}

blq = [bloque_json(a, t, d, h) for a, t, d, h, _ in BLOQUES]
for a in (A1, A2):   # control: toda línea con contenido debe estar explicada
    faltan = [i + 1 for i, l in enumerate(lineas[a]) if l.strip() and (i + 1) not in TABLAS[a]]
    assert not faltan, (a, faltan)
intro = ("httpx es una biblioteca de Python para hacer peticiones por internet, y OpenAlex es un catálogo abierto de "
         "obras académicas al que se le pregunta por una dirección web. Aquí aprendemos a preguntarle, a leer su "
         "respuesta en formato JSON y a reconstruir el resumen de cada artículo.")
(AQUI / "explicaciones.json").write_bytes((json.dumps(
    {"episodio": "03", "titulo": "Primera búsqueda en OpenAlex", "archivo": A1, "archivo_complementario": A2,
     "intro_tecnologia": intro, "bloques": blq, "salida": "salida.txt"}, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))

# --- código con anotaciones para el libro ---
def codigo_anotado(arch, d, h):
    salida, notas, k = [], [], 0
    for n in range(d, h + 1):
        l = lineas[arch][n - 1]
        if n in TABLAS[arch]:
            k += 1
            q, p, r = TABLAS[arch][n]
            salida.append(f"{l}  # <{k}>")
            notas.append(f"{k}. {q} {p} {r}")
        else:
            salida.append(l)
    return "\n".join(salida), "\n".join(notas)

def seccion(arch, tit, d, h):
    c, n = codigo_anotado(arch, d, h)
    return f"### {tit}\n\nLíneas {d} a {h} de `{arch}`.\n\n```python\n{c}\n```\n{n}\n"

todas = "\n".join(seccion(a, t, d, h) for a, t, d, h, _ in BLOQUES if a == A1)
todas_o = "\n".join(seccion(a, t, d, h) for a, t, d, h, _ in BLOQUES if a == A2)
salida_txt = (AQUI / "salida.txt").read_text(encoding="utf-8").rstrip("\n")
plantilla = (AQUI / "plantilla_qmd.txt").read_text(encoding="utf-8")
qmd = plantilla.replace("{{CODIGO_PASO1}}", todas).replace("{{CODIGO_OPENALEX}}", todas_o).replace("{{SALIDA}}", salida_txt)
(RAIZ / "libros" / "curso" / "ep03-openalex.qmd").write_bytes(qmd.encode("utf-8"))
print("listo:", sum(len(b["pasos"]) for b in blq), "líneas explicadas")

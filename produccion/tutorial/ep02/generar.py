r"""Genera explicaciones.json y la sección «El código, línea por línea» de libros/curso/ep02-apis.qmd.
Lee .env.example y .gitignore para que 'linea' y 'codigo' coincidan exactamente.
Correr desde la raíz: .venv\Scripts\python.exe produccion\tutorial\ep02\generar.py
El qmd debe tener la marca @@CODIGO@@ (la primera vez) o el bloque entre <!-- CODIGO-INICIO --> y <!-- CODIGO-FIN -->."""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).parent
QMD = RAIZ / "libros" / "curso" / "ep02-apis.qmd"

# (linea, que_hace, para_que, resultado)
ENV = {
    "titulo": ".env.example",
    "intro": "El primer archivo es `.env.example`: una plantilla. Tú la copias, la renombras a `.env` y pones tu clave.",
    "bloques": [
        ("La clave de OpenAlex", 1, 3, [
            (1, "Es un comentario (empieza con `#`): Python y la app lo ignoran, es una nota para ti. Dice que copies este archivo como `.env` y pongas tu clave gratuita.",
             "Te indica el paso humano que el código no puede hacer por ti: sacar la clave en la página de OpenAlex.",
             "Ninguno en pantalla; solo orienta a quien lee el archivo."),
            (2, "Otro comentario: explica que sin clave la app funciona, pero comparte un saldo diario pequeño con toda tu red.",
             "Te dice que la clave es opcional, aunque conviene tenerla [doc: OpenAlex da 0.10 USD diarios sin clave y 1 USD con clave].",
             "Ninguno en pantalla; si no pones clave, NexuZ igual busca."),
            (3, "Declara una variable de entorno: el nombre `OPENALEX_API_KEY`, el signo `=` y, a la derecha, el valor. Aquí el valor va vacío.",
             "Cuando pegues tu clave después del `=` en tu `.env`, `python-dotenv` la leerá y NexuZ se la mandará a OpenAlex con cada búsqueda.",
             "En la plantilla queda vacía a propósito; en tu `.env` la clave quedaría pegada justo después del `=`, sin comillas ni espacios."),
        ]),
        ("Fuentes de pago (apagadas)", 5, 14, [
            (5, "Título de sección en comentario: las fuentes de pago están apagadas mientras su clave esté vacía y debes usar solo tu clave propia.",
             "Protege de usar claves ajenas y remite al detalle en `docs/FUENTES_DE_PAGO.md`.",
             "Ninguno en pantalla."),
            (6, "Comentario sobre ScienceDirect (Elsevier): exige una suscripción de tu institución y trae el enlace a sus términos.",
             "Recuerda que no basta tener la clave: hay que tener el permiso de la institución.",
             "Ninguno en pantalla."),
            (7, "Variable `ELSEVIER_API_KEY` con un `#` delante: está comentada, así que NexuZ no la ve.",
             "Si algún día tienes la clave de tu institución, quita el `#` y pégala; mientras tanto la fuente queda apagada.",
             "Con el `#`, la fuente de Elsevier no se usa."),
            (8, "Igual que la anterior: `ELSEVIER_INSTTOKEN` comentada. Es un segundo dato que a veces pide Elsevier.",
             "Se usa junto con la clave anterior solo si tu institución te lo da.",
             "Con el `#`, no se usa."),
            (9, "Comentario sobre Springer Nature: uso personal y no comercial, sin multiplicar claves.",
             "Te avisa la regla de uso antes de pedir la clave.",
             "Ninguno en pantalla."),
            (10, "Variable `SPRINGER_API_KEY` comentada: lugar para tu clave de Springer.",
             "Quita el `#` solo si ya sacaste tu propia clave.",
             "Con el `#`, la fuente de Springer queda apagada."),
            (11, "Comentario sobre IEEE Xplore: solo para clientes IEEE, sin guardar caché ni usarla en IA.",
             "Avisa una restricción de licencia importante para un proyecto con LLM.",
             "Ninguno en pantalla."),
            (12, "Variable `IEEE_API_KEY` comentada.",
             "Lugar para la clave de IEEE, si eres cliente.",
             "Con el `#`, queda apagada."),
            (13, "Comentario sobre Web of Science Starter: prueba de 50 llamadas por día, con enlace a sus términos.",
             "Te dice el límite antes de que lo gastes.",
             "Ninguno en pantalla."),
            (14, "Variable `WOS_API_KEY` comentada.",
             "Lugar para la clave de Web of Science.",
             "Con el `#`, queda apagada."),
        ]),
        ("Fuentes gratuitas opcionales", 16, 21, [
            (16, "Título de sección en comentario: fuentes gratuitas que puedes activar si quieres.",
             "Separa lo gratuito de lo de pago.",
             "Ninguno en pantalla."),
            (17, "Comentario sobre Semantic Scholar: funciona sin clave; con clave tiene su propio límite; uso no comercial y atribución obligatoria.",
             "Te recuerda la condición de uso (citar la fuente).",
             "Ninguno en pantalla."),
            (18, "Segunda línea del comentario anterior con el enlace a la licencia de Semantic Scholar.",
             "Para que puedas leer los términos completos.",
             "Ninguno en pantalla."),
            (19, "Variable `SEMANTIC_SCHOLAR_API_KEY` comentada.",
             "Opcional: con clave, esa fuente tiene su propio límite.",
             "Semantic Scholar es una fuente extra apagada por defecto; si algún día la activas, funciona aunque esta línea siga comentada."),
            (20, "Comentario sobre Unpaywall: corrige el color verde o morado de acceso abierto por DOI y pide TU correo en cada consulta.",
             "Explica por qué esta variable es tu correo y no una clave, y que solo se usa si tú lo pones.",
             "Ninguno en pantalla."),
            (21, "Variable `UNPAYWALL_EMAIL` comentada: lugar para tu correo.",
             "Si lo activas, NexuZ manda tu correo a Unpaywall en cada consulta; por eso nunca se manda sin tu permiso.",
             "Con el `#`, no se manda nada."),
        ]),
    ],
}

GIT = {
    "titulo": ".gitignore",
    "intro": "El segundo archivo es `.gitignore`: una lista de lo que Git debe ignorar. Git es el programa que guarda el historial del proyecto y lo sube a GitHub. Lo que está aquí nunca se sube.",
    "bloques": [
        ("Lo que nunca se sube: claves y entorno", 1, 4, [
            (1, "Ignora la carpeta `.venv/` (la barra final indica carpeta): tu caja de herramientas de Python del episodio 1.",
             "Pesa mucho y cada quien puede recrearla con `pip install -r requirements.txt`.",
             "Git no la sube a GitHub."),
            (2, "Ignora el archivo `.env`, justo donde pegaste tu clave. Es la línea más importante de este episodio.",
             "Evita que tu clave se publique por accidente: cualquiera que la vea podría gastar tu saldo.",
             "Aunque hagas `git add .`, el `.env` no entra; `.env.example` sí, porque está vacío."),
            (3, "Ignora las carpetas `__pycache__/`, donde Python guarda copias ya traducidas de tus archivos.",
             "Son archivos automáticos, sin valor para quien descarga el proyecto.",
             "No se suben."),
            (4, "Ignora todo archivo que termine en `.pyc` (el `*` significa «cualquier nombre»).",
             "Son esas mismas copias traducidas de Python.",
             "No se suben."),
        ]),
        ("Datos locales y resultados", 5, 12, [
            (5, "Ignora `datos/cache/`: las respuestas de OpenAlex guardadas en tu compu.",
             "Es la caché que evita gastar saldo dos veces; se regenera sola.",
             "No se sube."),
            (6, "Ignora `datos/sesiones/`: tus sesiones de uso de la app.",
             "Son datos de tu uso personal, no del proyecto.",
             "No se suben."),
            (7, "Ignora `datos/etiquetas/`: archivos CSV con las etiquetas de tus sesiones de uso.",
             "Son datos de tu uso personal, no del proyecto.",
             "No se suben."),
            (8, "Ignora `datos/nltk_data/`: listas de palabras que descarga la biblioteca nltk.",
             "Se vuelven a descargar solas.",
             "No se suben."),
            (9, "Ignora el archivo `datos/modelo.joblib`, el clasificador ya entrenado.",
             "Lo genera el paso del clasificador (`pasos/paso7_clasificador.py`), así que se puede volver a crear.",
             "No se sube."),
            (10, "Ignora todo lo que haya dentro de `resultados/`.",
             "Los resultados generados se ignoran por defecto.",
             "Nada de `resultados/` se sube, salvo la excepción de la línea siguiente."),
            (11, "Excepción: el signo `!` al inicio significa «esta sí». Se conserva `resultados/evaluacion/`.",
             "La evaluación sí debe quedar publicada para que se pueda revisar.",
             "Esa subcarpeta sí se sube."),
            (12, "Ignora `respaldo_v1/`: la copia de la primera versión del proyecto.",
             "Es un respaldo histórico que no hace falta publicar.",
             "No se sube."),
        ]),
        ("Producción pesada", 13, 18, [
            (13, "Comentario: explica que lo siguiente es producción pesada (videos y grabaciones) que se regenera con los scripts.",
             "Aclara por qué esos archivos no se suben.",
             "Ninguno en pantalla."),
            (14, "Ignora cualquier carpeta `salida/` dentro de `produccion/` (`**` significa «a cualquier profundidad»).",
             "Ahí caen los archivos pesados que generan los scripts de video.",
             "No se suben."),
            (15, "Ignora todos los archivos `.mp4`.",
             "Los videos pesan demasiado para Git; se regeneran.",
             "No se suben."),
            (16, "Ignora todos los archivos `.webm`.",
             "Mismo motivo: grabaciones pesadas.",
             "No se suben."),
            (17, "Ignora todos los archivos `.wav`.",
             "Audios sin comprimir: muy pesados.",
             "No se suben."),
            (18, "Ignora todos los archivos `.m4a`.",
             "Audios de narración que se regeneran.",
             "No se suben."),
        ]),
        ("Libros y otros", 19, 24, [
            (19, "Ignora `node_modules/`, la carpeta de bibliotecas de Node.js.",
             "Se recrea al instalar; pesa mucho.",
             "No se sube."),
            (20, "Ignora `_book/`, donde Quarto escribe el libro ya armado.",
             "El libro se reconstruye desde los `.qmd`.",
             "No se sube."),
            (21, "Ignora `_site/`, la salida de sitios web de Quarto.",
             "Mismo motivo: es producto, no fuente.",
             "No se sube."),
            (22, "Ignora `.quarto/`, la carpeta de trabajo interna de Quarto.",
             "Son archivos temporales.",
             "No se sube."),
            (23, "Excepción con `!`: sí se conserva `evaluacion/pozos/`.",
             "Los pozos de evaluación son parte de lo que se puede revisar.",
             "Esa carpeta sí se sube."),
            (24, "Ignora `pruebas/salida/`: lo que producen las pruebas en navegador.",
             "Son archivos generados al correr pruebas.",
             "No se sube."),
        ]),
    ],
}


def construir(arch):
    """Devuelve la lista de bloques con 'codigo' leído del archivo y revisa que las líneas existan."""
    lineas = (RAIZ / arch["titulo"]).read_text(encoding="utf-8").splitlines()
    salida = []
    for titulo, desde, hasta, pasos in arch["bloques"]:
        con_contenido = [i + 1 for i, t in enumerate(lineas) if desde <= i + 1 <= hasta and t.strip()]
        dados = [p[0] for p in pasos]
        assert dados == con_contenido, (arch["titulo"], titulo, dados, con_contenido)
        salida.append({"titulo": titulo, "archivo": arch["titulo"], "desde": desde, "hasta": hasta,
                       "pasos": [{"linea": n, "codigo": lineas[n - 1], "que_hace": a, "para_que": b, "resultado": c}
                                 for n, a, b, c in pasos]})
    return salida


def quarto(arch, bloques):
    """Texto Quarto: un bloque de código por grupo, con # <n> en cada línea con contenido."""
    partes = [arch["intro"], ""]
    for b in bloques:
        partes.append(f"**{b['titulo']}** (`{b['archivo']}`, líneas {b['desde']} a {b['hasta']}):\n")
        lineas = (RAIZ / b["archivo"]).read_text(encoding="utf-8").splitlines()
        notas = {p["linea"]: i + 1 for i, p in enumerate(b["pasos"])}
        partes.append("```bash")
        for n in range(b["desde"], b["hasta"] + 1):
            t = lineas[n - 1]
            partes.append(f"{t} # <{notas[n]}>" if n in notas else t)
        partes.append("```")
        for i, p in enumerate(b["pasos"]):
            partes.append(f"{i + 1}. **`{p['codigo'][:60]}{'…' if len(p['codigo']) > 60 else ''}`**: {p['que_hace']} {p['para_que']} Resultado: {p['resultado']}")
        partes.append("")
    return "\n".join(partes)


if __name__ == "__main__":
    b_env, b_git = construir(ENV), construir(GIT)
    datos = {
        "episodio": "02",
        "titulo": "Conseguir las APIs: OpenAlex y Ollama",
        "archivo": ".env.example",
        "archivos": [".env.example", ".gitignore"],
        "intro_tecnologia": "Una API es una puerta con reglas por la que un programa le pide cosas a otro: NexuZ le pide artículos a OpenAlex por internet y le pide una pregunta a Ollama, que corre el modelo de lenguaje (LLM) dentro de tu propia computadora. Para usar OpenAlex conviene tener una clave gratuita; esa clave va en el archivo .env, y el archivo .gitignore se encarga de que nunca se suba a GitHub.",
        "bloques": b_env + b_git,
        "salida": "salida.txt",
    }
    (AQUI / "explicaciones.json").write_bytes(
        (json.dumps(datos, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    texto = "<!-- CODIGO-INICIO -->\n" + quarto(ENV, b_env) + "\n" + quarto(GIT, b_git) + "\n<!-- CODIGO-FIN -->"
    src = QMD.read_text(encoding="utf-8")
    if "@@CODIGO@@" in src:
        src = src.replace("@@CODIGO@@", texto)
    else:
        src = re.sub(r"<!-- CODIGO-INICIO -->.*<!-- CODIGO-FIN -->", lambda m: texto, src, flags=re.S)
    QMD.write_bytes(src.encode("utf-8"))
    print("explicaciones.json y qmd actualizados:", len(b_env) + len(b_git), "bloques")

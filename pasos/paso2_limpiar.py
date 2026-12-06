"""Paso 2. Limpiar los textos, quitar artículos repetidos y convertirlos en vectores TF-IDF."""
import re

import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer, strip_accents_unicode

from pasos import RAIZ

nltk.data.path.append(str(RAIZ / "datos" / "nltk_data"))

# Una "palabra" son 3 letras o más, sin números (así "2023" o "co2" no entran).
PATRON = r"(?u)\b[^\W\d_]{3,}\b"

# Palabras que salen en casi cualquier artículo científico y no dicen de qué trata.
DOMINIO = ["study", "studies", "results", "result", "paper", "using", "used", "use", "based",
           "method", "methods", "approach", "analysis", "propose", "proposed", "show", "shows",
           "also", "however", "abstract", "background", "objective", "conclusion", "elsevier",
           "rights", "reserved", "research", "article", "findings", "authors",
           "estudio", "resultados", "articulo", "trabajo", "mediante", "analisis", "objetivo"]


def lista_stopwords():
    """Stopwords de NLTK en inglés y español, más las de dominio, sin acentos.
    Se cortan con el mismo PATRON que el texto ("don't" queda como "don")."""
    palabras = stopwords.words("english") + stopwords.words("spanish") + DOMINIO
    return sorted({t for p in palabras for t in re.findall(PATRON, strip_accents_unicode(p.lower()))})


def texto(registro):
    """Título + resumen, sin etiquetas como <p>, sin LaTeX (como infty o $x$) y sin la nota de derechos (©...)."""
    resumen = re.sub(r"©.*", "", registro["resumen"] or "")
    return re.sub(r"<[^>]+>|\\[a-zA-Z]+|\$[^$]*\$", " ", registro["titulo"] + ". " + resumen)


def quitar_repetidos(registros):
    """Se queda con el primero de cada artículo que repita id, DOI o título."""
    vistos, unicos = set(), []
    for r in registros:
        titulo = re.sub(r"\W+", " ", strip_accents_unicode(r["titulo"].lower())).strip()
        claves = {r["openalex_id"], r["doi"], titulo} - {"", None}
        if not claves & vistos:
            unicos.append(r)
        vistos |= claves
    return unicos


def crear_vectorizador():
    """TF-IDF con palabras sueltas y pares de palabras que salgan en al menos 2 artículos."""
    return TfidfVectorizer(strip_accents="unicode", stop_words=lista_stopwords(), token_pattern=PATRON,
                           ngram_range=(1, 2), min_df=2, sublinear_tf=True)


def vectorizar(textos):
    """Devuelve el vectorizador y la matriz X (un renglón por artículo, cada renglón mide 1)."""
    vec = crear_vectorizador()
    return vec, vec.fit_transform(textos)

"""Paso 7 (técnica extra). Clasificación supervisada: aprender de las etiquetas 1 y 0 qué es relevante."""
import warnings

import joblib
import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.exceptions import UndefinedMetricWarning
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline

from pasos import RAIZ
from pasos.paso2_limpiar import crear_vectorizador

# El clasificador tonto nunca dice "relevante", así que su precisión es 0/0; sklearn avisa y la cuenta como 0.
warnings.filterwarnings("ignore", category=UndefinedMetricWarning)
MODELO = RAIZ / "datos" / "modelo.joblib"
METRICAS = ["precision", "recall", "f1"]


def entrenar(textos, y):
    """Validación cruzada de TF-IDF + regresión logística contra un clasificador "tonto" que
    siempre dice la clase más común. Después entrena con todo y guarda el modelo."""
    y = np.array(y)
    pliegues = StratifiedKFold(n_splits=min(5, np.bincount(y).min()), shuffle=True, random_state=42)
    modelo = make_pipeline(crear_vectorizador(), LogisticRegression(class_weight="balanced", max_iter=1000))
    tabla = {}
    for nombre, m in [("regresion_logistica", modelo), ("tonto", DummyClassifier(strategy="most_frequent"))]:
        cv = cross_validate(m, textos, y, cv=pliegues, scoring=METRICAS)
        tabla[nombre] = {s: f"{cv['test_' + s].mean():.3f} ± {cv['test_' + s].std():.3f}" for s in METRICAS}

    modelo.fit(textos, y)
    joblib.dump(modelo, MODELO)
    pesos = modelo[-1].coef_[0]                     # peso de cada término en la decisión
    nombres = modelo[0].get_feature_names_out()
    orden = np.argsort(pesos)
    return pd.DataFrame(tabla), list(nombres[orden[::-1][:10]]), list(nombres[orden[:10]])


def probabilidades(textos):
    """Probabilidad de ser relevante según el modelo guardado; None si aún no se entrena."""
    if not MODELO.exists():
        return None
    return joblib.load(MODELO).predict_proba(textos)[:, 1]

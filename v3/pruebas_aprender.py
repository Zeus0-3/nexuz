"""Prueba a mano de aprender.py con vectores de 3 numeros. Correr: .venv/Scripts/python -m v3.pruebas_aprender"""
import numpy as np

from v3.aprender import aviso_ronda, mmr, rocchio

X = np.array([[1, 0, 0], [0, 1, 0], [0.9, 0.1, 0], [0, 0, 1.0]])
q = np.array([1, 0, 0])

# Rocchio, a mano: q + 0.75*[0,1,0] - 0.15*[0,0,1] = [1, 0.75, -0.15] -> sin negativos [1, 0.75, 0]
assert np.allclose(rocchio(q, X, [1], [3]), [1, 0.75, 0])
# dejados 0 y 2: media [0.95, 0.05, 0] -> q + 0.75*media = [1.7125, 0.0375, 0]
assert np.allclose(rocchio(q, X, [0, 2], []), [1.7125, 0.0375, 0])

# MMR con lambda 0.5: primero el 0 (0.5*1). Luego: doc2 = 0.5*0.9 - 0.5*0.994 = -0.047,
# doc1 = 0.5*0.5 - 0 = 0.25, doc3 = 0.5*0.1 - 0 = 0.05 -> gana el 1 aunque el 2 era mas parecido
assert mmr([1, 0.5, 0.9, 0.1], X, 2, lambda_=0.5) == [0, 1]
# con lambda 1 solo cuenta la similitud: [0, 2]
assert mmr([1, 0.5, 0.9, 0.1], X, 2, lambda_=1) == [0, 2]


class Vec:   # imita a TfidfVectorizer
    def get_feature_names_out(self):
        return np.array(["sol", "viento", "agua"])


# dejados 0: [1,0,0]; tirados 1,3: [0,0.5,0.5] -> diferencia [1, -0.5, -0.5]
assert aviso_ronda(X, Vec(), [0], [1, 3]) == {"suben": ["sol"], "bajan": ["agua", "viento"]}
print("aprender.py: todas las pruebas pasan")

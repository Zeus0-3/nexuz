"""Demo del episodio 04: caché, error 429 y fuentes extra. Sin red y sin gastar saldo.
Correr desde la raíz del repo con el Python de .venv (ver COMO_FUNCIONA del curso).
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # raíz del repo

import httpx

from v3 import fuentes, sesion
from v3.fuentes import openalex

llamadas = []   # cuántas veces intentó ir a internet


class Respuesta429:
    status_code = 429


def internet_falso(*args, **kwargs):
    llamadas.append(args[0])
    return Respuesta429()   # cualquier salida a internet responde "se acabó el saldo"


httpx.get = internet_falso
bitacora_real = fuentes.REGISTRO
tamano_antes = bitacora_real.stat().st_size if bitacora_real.exists() else None   # para comprobar que no cambia
fuentes.REGISTRO = Path(tempfile.mkdtemp()) / "registro.csv"   # no tocamos la bitácora real

CONSULTA = '"earth-to-air heat exchanger" OR "earth-air heat exchanger"'

print("== 1. El nombre de la caché es un hash SHA-1 ==")
parametros = {"search.title_and_abstract": CONSULTA, "filter": openalex.armar_filtro({"tipo_intencion": "article|review"}),
              "per_page": 100, "select": openalex.CAMPOS}
hash_ = hashlib.sha1(json.dumps(["openalex", openalex.URL, parametros], sort_keys=True).encode()).hexdigest()
print("hash:", hash_)
ruta = fuentes.CACHE / f"openalex_{hash_}.json"
print("¿existe el archivo en la caché?", ruta.exists(), "-", ruta.name)

print("\n== 2. Buscar con caché: cero llamadas a internet ==")
s = {"pregunta": CONSULTA, "intencion": "como_lo_hicieron"}
registros = sesion.buscar(s)
print("registros devueltos:", len(registros))
print("primer título:", registros[0]["titulo"])
print("llamadas a internet:", len(llamadas))

print("\n== 3. Una consulta que no está en caché: la fuente responde 429 ==")
try:
    fuentes.pedir("openalex", openalex.URL, {"search.title_and_abstract": "consulta de prueba sin caché"})
except fuentes.SinSaldo as error:
    print("SinSaldo:", error)
print("llamadas a internet:", len(llamadas))
print("bitácora temporal:")
print(fuentes.REGISTRO.read_text(encoding="utf-8").strip().splitlines()[-1])
tamano_despues = bitacora_real.stat().st_size if bitacora_real.exists() else None
print("(la bitácora real, datos/registro.csv, no se tocó:", tamano_antes == tamano_despues, ")")

print("\n== 4. Fuentes extra: si una falla, las demás siguen ==")
s = {"pregunta": CONSULTA, "intencion": "como_lo_hicieron", "fuentes_extra": ["doab"]}
registros = sesion.buscar(s)   # doab intentará salir a internet y recibirá el 429 falso
print("registros que sí llegaron (OpenAlex):", len(registros))
print("avisos:", s.get("avisos_fuentes"))
s = {"pregunta": CONSULTA, "intencion": "como_lo_hicieron"}   # sin "fuentes_extra": apagadas por defecto
sesion.buscar(s)
print("sin fuentes_extra, ¿hay avisos?", "avisos_fuentes" in s)

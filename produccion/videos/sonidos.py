"""Mezcla la pista de efectos de un video (teclas, transiciones, apariciones y fondo musical) con numpy.

Uso desde Python:
    from sonidos import pista
    pista([{"t": 0.5, "tipo": "teclas", "texto": "$ nexuz episodio 05", "ms_por_letra": 55},
           {"t": 2.4, "tipo": "aparece"}, {"t": 6.0, "tipo": "transicion"}], 30.0, "efectos.wav")
Los sonidos salen de produccion/sonidos/ (si faltan, se generan con generar.py)."""
import subprocess
import sys
import wave
import zlib
from functools import cache
from pathlib import Path

import numpy as np

SONIDOS = Path(__file__).resolve().parent.parent / "sonidos"
SR = 48000
# volumen de cada efecto respecto a su archivo (que llega a -3 dBFS)
GANANCIA_DB = {"tecla": -10, "enter": -8, "transicion": -9, "aparece": -11}
FONDO_ENTRA_S, FONDO_SALE_S = 2.0, 3.0   # entrada y salida graduales del fondo


@cache
def leer(nombre):
    archivo = SONIDOS / f"{nombre}.wav"
    if not archivo.exists():
        subprocess.run([sys.executable, str(SONIDOS / "generar.py")], check=True)
    with wave.open(str(archivo), "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
        return x.reshape(-1, w.getnchannels()).T


def pista(eventos, duracion_s, salida_wav, fondo=True, volumen_fondo_db=-30, efectos_db=0.0, semilla=0):
    """Escribe un WAV (48 kHz, estéreo, 16 bit) de `duracion_s` segundos.

    eventos: lista de dicts con "t" (s, inicio del sonido) y "tipo":
      "teclas" (+ "texto", "ms_por_letra", opcionales "enter" (True) y "enter_ms" tras la última letra),
      "transicion" o "aparece".
    volumen_fondo_db: nivel RMS del fondo en la mezcla (dBFS). efectos_db: ajuste extra a todos los efectos."""
    rng = np.random.default_rng(zlib.crc32(str(semilla).encode()))
    n = int(round(duracion_s * SR))
    mezcla = np.zeros((2, n))

    def poner(nombre, t, db):
        x = leer(nombre) * 10 ** ((db + efectos_db) / 20)
        i = int(round(t * SR))
        if i < 0:
            x, i = x[:, -i:], 0
        x = x[:, :max(0, n - i)]
        mezcla[:, i:i + x.shape[1]] += x

    for e in eventos:
        if e["tipo"] == "teclas":
            paso, anterior = e.get("ms_por_letra", 55) / 1000, 0
            for k, letra in enumerate(e["texto"]):
                anterior = rng.choice([v for v in (1, 2, 3, 4) if v != anterior])   # nunca la misma dos veces
                db = GANANCIA_DB["tecla"] + rng.uniform(-2.5, 1.0) - (2.5 if letra == " " else 0)
                poner(f"tecla_{anterior}", e["t"] + k * paso + rng.uniform(-0.006, 0.006), db)
            if e.get("enter", True):
                fin = e["t"] + (len(e["texto"]) - 1) * paso
                poner("enter", fin + e.get("enter_ms", 250) / 1000, GANANCIA_DB["enter"])
        else:
            poner(e["tipo"], e["t"], GANANCIA_DB[e["tipo"]] + rng.uniform(-1, 0))

    if fondo:
        f = leer("fondo")
        f = np.tile(f, (1, n // f.shape[1] + 1))[:, :n]       # en bucle (el archivo empalma consigo mismo)
        f *= 10 ** (volumen_fondo_db / 20) / np.sqrt(np.mean(f ** 2))
        entra, sale = min(int(FONDO_ENTRA_S * SR), n // 4), min(int(FONDO_SALE_S * SR), n // 4)
        f[:, :entra] *= np.sin(np.linspace(0, np.pi / 2, entra)) ** 2
        f[:, n - sale:] *= np.cos(np.linspace(0, np.pi / 2, sale)) ** 2
        mezcla += f

    pico = np.abs(mezcla).max()
    if pico > 0.89:   # protección: nunca por encima de -1 dBFS
        mezcla *= 0.89 / pico
    Path(salida_wav).parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(salida_wav), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.round(mezcla.T * 32767).astype("<i2").tobytes())
    return Path(salida_wav)

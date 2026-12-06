"""Sintetiza los efectos de sonido de los videos con numpy (nada descargado: autoría propia, CC BY-SA 4.0).

Uso: python produccion/sonidos/generar.py
Escribe en esta carpeta WAV de 48 kHz, estéreo, 16 bit: tecla_1..4, enter, transicion, aparece y fondo.
Detalles en COMO_FUNCIONA.md."""
import wave
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
SR = 48000          # muestras por segundo
PICO_DB = -3.0      # pico máximo de cada archivo (dBFS)
rng = np.random.default_rng(2026)   # semilla fija: siempre salen los mismos sonidos


# ---------- utilidades ----------
def tiempo(seg):
    return np.arange(int(seg * SR)) / SR


def filtro(x, bajo=None, alto=None, orden=2):
    """Filtro suave en frecuencia (FFT): deja pasar entre `bajo` y `alto` Hz. Es circular (sirve para el bucle)."""
    f = np.fft.rfftfreq(x.shape[-1], 1 / SR)
    g = np.ones_like(f)
    if bajo:
        g *= 1 / np.sqrt(1 + (bajo / np.maximum(f, 1e-3)) ** (2 * orden))
    if alto:
        g *= 1 / np.sqrt(1 + (f / alto) ** (2 * orden))
    return np.fft.irfft(np.fft.rfft(x) * g, n=x.shape[-1])


def amortiguado(f, tau, seg, fase=0.0):
    """Seno que se apaga con constante de tiempo `tau` (s)."""
    t = tiempo(seg)
    return np.sin(2 * np.pi * f * t + fase) * np.exp(-t / tau)


def estereo(x, pan=0.0):
    """Mono -> estéreo con paneo de potencia constante (pan de -1 izquierda a 1 derecha)."""
    a = (pan + 1) * np.pi / 4
    return np.vstack([x * np.cos(a), x * np.sin(a)]) * np.sqrt(2)


def bordes(x, ms_ini=0.5, ms_fin=8):
    """Rampa corta al inicio y al final para que no haya clics digitales."""
    x = x.copy()
    a, b = int(ms_ini * SR / 1000), int(ms_fin * SR / 1000)
    if a:
        x[..., :a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    x[..., -b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x


def guardar(nombre, x, con_bordes=True):
    x = bordes(x) if con_bordes else x
    x = x / np.abs(x).max() * 10 ** (PICO_DB / 20)
    pcm = np.round(x.T * 32767).astype("<i2")
    with wave.open(str(AQUI / nombre), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"  {nombre}: {x.shape[1] / SR:.2f} s")


def poner(destino, x, seg):
    i = int(seg * SR)
    destino[i:i + len(x)] += x[:len(destino) - i]


# ---------- teclado ----------
def golpe(grave, brillo, fuerza, seg):
    """Un golpe de tecla: chasquido de plástico + cuerpo grave + un poco de traqueteo."""
    n = int(seg * SR)
    t = tiempo(seg)
    chasquido = filtro(rng.standard_normal(n), bajo=2500, alto=9000) * np.exp(-t / 0.0012)
    cuerpo = amortiguado(grave, 0.016, seg) + 0.35 * amortiguado(brillo, 0.005, seg, fase=1.0)
    traqueteo = filtro(rng.standard_normal(n), bajo=1500, alto=5000) * np.exp(-t / 0.008)
    return fuerza * (0.55 * chasquido + 0.9 * cuerpo + 0.25 * traqueteo)


def tecla(grave, brillo, retorno_ms, pan):
    x = np.zeros(int(0.16 * SR))
    poner(x, golpe(grave, brillo, 1.0, 0.09), 0.0)
    poner(x, golpe(grave * 1.3, brillo * 1.15, 0.3, 0.05), retorno_ms / 1000)   # la tecla regresa
    return estereo(filtro(x, bajo=90, alto=7000), pan)


def enter():
    x = np.zeros(int(0.28 * SR))
    poner(x, golpe(150, 820, 1.0, 0.14), 0.0)
    poner(x, golpe(190, 950, 0.45, 0.08), 0.007)    # estabilizador de la tecla larga
    poner(x, golpe(210, 1100, 0.3, 0.06), 0.115)    # retorno
    return estereo(filtro(x, bajo=70, alto=6000), 0.08)


# ---------- transición y aparición ----------
def transicion(seg=0.7, pico=0.36):
    """«Whoosh»: ruido por un pasabanda que sube de 350 a 2600 Hz, con paneo de izquierda a derecha."""
    n = int(seg * SR)
    t = tiempo(seg)
    fc = 350 * (2600 / 350) ** np.clip(t / 0.55, 0, 1)
    env = np.where(t < pico, np.sin(np.pi / 2 * t / pico) ** 2,
                   np.cos(np.pi / 2 * np.clip((t - pico) / (seg - pico), 0, 1)) ** 2)
    canales = []
    for c in range(2):
        ruido = rng.standard_normal(n).tolist()
        k = (2 * np.sin(np.pi * fc / SR)).tolist()
        y, bajo, banda = [], 0.0, 0.0
        for xn, kn in zip(ruido, k):            # filtro de estado variable (Chamberlin), Q ~ 1.4
            alto = xn - bajo - 0.7 * banda
            banda += kn * alto
            bajo += kn * banda
            y.append(banda)
        canales.append(np.array(y))
    x = np.vstack(canales) * env
    x += 0.4 * filtro(rng.standard_normal(n), alto=180) * env    # un poco de cuerpo grave
    pan = np.linspace(-0.5, 0.5, n)
    a = (pan + 1) * np.pi / 4
    return x * np.vstack([np.cos(a), np.sin(a)]) * np.sqrt(2)


def aparece(seg=1.0):
    """Brillo corto: un «pop» grave y un arpegio La-Mi-La agudo que se apaga (en La, como el fondo)."""
    t = tiempo(seg)
    pop_f = 500 + 400 * np.exp(-t / 0.012)
    pop = np.sin(2 * np.pi * np.cumsum(pop_f) / SR) * np.exp(-t / 0.025) * 0.6
    x = estereo(pop)
    for retraso, f, amp in ((0.0, 880.0, 0.5), (0.03, 1318.5, 0.4), (0.06, 1760.0, 0.3)):
        for c, desv in ((0, -1.2), (1, 1.2)):   # leve desafinación entre canales: más amplitud
            nota = np.zeros(len(t))
            tt = tiempo(seg - retraso)
            env = (1 - np.exp(-tt / 0.004)) * np.exp(-tt / 0.22)
            nota[len(t) - len(tt):] = (np.sin(2 * np.pi * (f + desv) * tt) + 0.15 * np.sin(4 * np.pi * (f + desv) * tt)) * env
            x[c] += amp * nota
    return filtro(x, bajo=120)


# ---------- cama musical ----------
ACORDES = [  # notas MIDI; 8 acordes de 9 s = 72 s (La menor, tranquilo)
    [45, 52, 60, 64, 71],   # Am9
    [41, 48, 57, 64, 67],   # Fmaj7
    [48, 55, 62, 64, 67],   # C(add9)
    [43, 50, 59, 62, 64],   # G6
    [45, 52, 57, 60, 67],   # Am7
    [41, 48, 55, 60, 69],   # Fmaj9
    [48, 55, 60, 64, 71],   # Cmaj7
    [40, 47, 55, 59, 62],   # Em7
]


def nota_pad(midi, seg):
    """Tres voces ligeramente desafinadas con armónicos suaves (tipo cuerdas sintéticas)."""
    f0 = 440 * 2 ** ((midi - 69) / 12)
    t = tiempo(seg)
    x = np.zeros((2, len(t)))
    for cents, pan in ((-7, -0.6), (0, 0.0), (7, 0.6)):
        f = f0 * 2 ** (cents / 1200)
        voz = sum(np.sin(2 * np.pi * f * h * t + rng.uniform(0, 2 * np.pi)) / h ** 1.7 / (1 + (f * h / 1400) ** 2)
                  for h in range(1, 7))
        x += estereo(voz, pan)
    return x


def fondo(por_acorde=9.0, cruce=3.0):
    """Pad de 72 s que se repite sin salto: todo se suma de forma circular (lo que sobra al final entra al inicio)."""
    total = int(len(ACORDES) * por_acorde * SR)
    x = np.zeros((2, total))
    largo = por_acorde + cruce
    t = tiempo(largo)
    env = np.minimum(1, np.minimum(t / cruce, (largo - t) / cruce))
    env = np.sin(np.pi / 2 * env)            # cruce de potencia constante entre acordes
    for i, notas in enumerate(ACORDES):
        acorde = sum(nota_pad(m, largo) * (0.6 if m < 50 else 1.0) for m in notas) * env
        idx = (int((i * por_acorde - cruce / 2) * SR) + np.arange(len(t))) % total
        x[:, idx] += acorde
    # reverberación circular: convolución con ruido que decae (~4 s), distinta en cada canal
    rt = tiempo(4.0)
    for c in range(2):
        ir = np.zeros(total)
        ir[:len(rt)] = filtro(rng.standard_normal(len(rt)), alto=3000) * np.exp(-rt / 0.6)
        humedo = np.fft.irfft(np.fft.rfft(x[c]) * np.fft.rfft(ir), n=total)
        x[c] = x[c] / np.std(x[c]) + 0.8 * humedo / np.std(humedo)
    return filtro(x, bajo=55, alto=2200)


if __name__ == "__main__":
    print("Generando sonidos en", AQUI)
    variantes = [(240, 1300, 62, -0.15), (275, 1450, 70, 0.1), (220, 1200, 58, -0.05), (300, 1550, 66, 0.18)]
    for i, v in enumerate(variantes, 1):
        guardar(f"tecla_{i}.wav", tecla(*v))
    guardar("enter.wav", enter())
    guardar("transicion.wav", transicion())
    guardar("aparece.wav", aparece())
    guardar("fondo.wav", fondo(), con_bordes=False)   # sin rampas: debe empalmar consigo mismo

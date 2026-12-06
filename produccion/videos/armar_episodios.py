"""Arma los videos de los 19 episodios del curso con armar.py, varios a la vez (la grabación es en tiempo real).
Uso: python produccion/videos/armar_episodios.py [--hilos 3] [--con-subtitulos] [05 11 ...]
Sin voz se arman sin subtítulos (los aproximados tapan el código). Bitácora en salida/episodios.log."""
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
# minutos aproximados del recorrido de cada episodio (para repartir: los largos primero)
DURACION = {"17": 24.1, "11": 19.8, "15": 17.9, "13": 14.9, "14": 14.9, "03": 12.1, "16": 9.4, "04": 8.5,
            "08": 7.9, "06": 7.2, "12": 6.5, "10": 6.1, "02": 5.9, "05": 5.8, "18": 4.8, "07": 3.2,
            "09": 2.8, "01": 2.3, "00": 0.8}


def armar(ep, extra, log):
    t = time.time()
    r = subprocess.run([sys.executable, str(AQUI / "armar.py"), str(AQUI / "montajes" / f"ep{ep}.json"), *extra],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    linea = f"ep{ep} {'ok' if r.returncode == 0 else 'FALLÓ'} en {(time.time() - t) / 60:.1f} min"
    with open(log, "a", encoding="utf-8") as f:
        f.write(linea + "\n" + (r.stderr[-1500:] if r.returncode else ""))
    print(linea, flush=True)
    return r.returncode == 0


if __name__ == "__main__":
    args = sys.argv[1:]
    hilos = int(args[args.index("--hilos") + 1]) if "--hilos" in args else 3
    extra = [] if "--con-subtitulos" in args else ["--sin-subtitulos"]
    pedidos = [a for a in args if a.isdigit() and len(a) == 2] or list(DURACION)
    pedidos.sort(key=lambda e: -DURACION.get(e, 5))
    log = AQUI / "salida" / "episodios.log"
    log.parent.mkdir(exist_ok=True)
    with ThreadPoolExecutor(hilos) as pool:
        bien = list(pool.map(lambda e: armar(e, extra, log), pedidos))
    print(f"{sum(bien)} de {len(bien)} episodios listos en {AQUI / 'salida'}")

"""Usa las tarjetas gráficas en vez de cargar todo al procesador.

- NAVEGADOR: banderas para que Edge (Playwright) dibuje las páginas en la GPU NVIDIA (GTX 1650) con Direct3D 11.
- codec(): argumentos de ffmpeg para codificar H.264 en hardware. Prueba en orden Quick Sync (GPU Intel),
  NVENC (NVIDIA; con el driver 592 este ffmpeg no lo acepta: pide 610+) y, si nada sirve, libx264 (procesador).
  [probado 6-dic-2026: Edge -> GTX 1650; ffmpeg -> h264_qsv]
Uso: from gpu import NAVEGADOR, codec   ·   python produccion/videos/gpu.py  (muestra qué eligió)"""
import subprocess
from functools import cache

NAVEGADOR = ["--force_high_performance_gpu", "--use-angle=d3d11", "--enable-gpu-rasterization",
             "--ignore-gpu-blocklist", "--autoplay-policy=no-user-gesture-required"]

OPCIONES = [  # (nombre, argumentos de salida con calidad parecida a crf 18)
    ("h264_qsv", ["-c:v", "h264_qsv", "-preset", "medium", "-global_quality", "20", "-pix_fmt", "nv12"]),
    ("h264_nvenc", ["-c:v", "h264_nvenc", "-preset", "p5", "-cq", "19", "-pix_fmt", "yuv420p"]),
    ("libx264", ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p"]),
]


@cache
def codec():
    """Primer codificador que sí abre (prueba con 1 cuadro de 1920x1080)."""
    for nombre, args in OPCIONES:
        prueba = ["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "color=black:size=1920x1080",
                  "-frames:v", "1", *args, "-f", "null", "-"]
        if subprocess.run(prueba, capture_output=True).returncode == 0:
            return args
    return OPCIONES[-1][1]


if __name__ == "__main__":
    print("ffmpeg usará:", codec()[1])
    print("Edge usará:", " ".join(NAVEGADOR))

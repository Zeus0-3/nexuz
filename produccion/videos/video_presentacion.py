"""Graba la presentación completa como un solo video, con subtítulos sacados de las notas de cada diapositiva.

Uso: python produccion/videos/video_presentacion.py [--texto] [--sin-sonidos]
  --texto  solo muestra qué dirá cada diapositiva y cuánto dura (no graba).
Sale en produccion/videos/salida/:
  NexuZ_presentacion.mp4                (con subtítulos quemados)
  NexuZ_presentacion_sin_subtitulos.mp4 (para montar la voz de Zeus encima; ya trae efectos y fondo)
  NexuZ_presentacion.srt                (para subirlo aparte a YouTube)
Texto de cada diapositiva: presentacion/guion/hablado.json (si falta, se limpia su nota).
Cada diapositiva dura lo que tarda en leerse su texto (PALABRAS_POR_S), con los mínimos de abajo.
Rehacer cuando estén los resultados: python presentacion/armar.py y luego este script."""
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

from gpu import NAVEGADOR, codec   # dibuja en la GPU NVIDIA, codifica en la GPU Intel
from sonidos import pista          # teclas, transiciones y fondo (produccion/sonidos)

RAIZ = Path(__file__).resolve().parents[2]
HTML = RAIZ / "presentacion" / "NexuZ_presentacion.html"
HABLADO = RAIZ / "presentacion" / "guion" / "hablado.json"   # texto limpio por diapositiva (manda sobre la nota)
SALIDA = RAIZ / "produccion" / "videos" / "salida"
PALABRAS_POR_S = 2.4                     # ritmo de habla tranquilo
MIN_CORTINILLA, MIN_DIAPO, MIN_ANIMACION, MIN_VIDEO = 5, 7, 35, 60
OMITIR = {"Referencias"}                 # diapositivas de respaldo
PALABRAS_POR_SUB = 14
ESTILO = "FontName=Arial,FontSize=15,Outline=1,BorderStyle=3,BackColour=&H99000000,MarginV=12"


def hablado(nota, cortinilla):
    """De la nota del presentador saca solo lo que se dice."""
    if nota.startswith("PENDIENTE"):
        return "Resultados: pendientes de la evaluación a ciegas."
    citas = re.findall(r"«([^»]+)»", nota)
    if citas and (cortinilla or re.search(r"\b(di|decir)\b", nota, re.I)):
        return " ".join(citas)
    t = re.sub(r"\[[^\]]*\]", "", nota)                        # marcas [0:05–0:20], [doc], …
    t = re.sub(r"\((?:Si |\d)[^)]*\)", "", t)                   # (Si el QR…), (5:00)
    t = re.sub(r"^\s*(Cortinilla[^.]*\.\s*)?(Tiempo:\s*)?\d+:\d\d(\s*[–-]\s*\d+:\d\d)?\.?\s*", "", t)
    t = re.sub(r"^\s*Cortinilla[^.]*\.\s*", "", t)
    return re.sub(r"\s+", " ", t).strip()


def plan(pg):
    diapos = pg.evaluate("""slides.map((s, i) => ({i, titulo: s.dataset.title || s.getAttribute('data-titulo') || '',
        nota: s.getAttribute('data-notes') || '', cortinilla: s.hasAttribute('data-comando'), comando: s.getAttribute('data-comando') || '',
        animacion: !!s.querySelector('iframe'), video: !!s.querySelector('video')}))""")
    limpio = json.loads(HABLADO.read_text(encoding="utf-8")) if HABLADO.exists() else {}
    salida = []
    for d in diapos:
        if d["titulo"] in OMITIR:
            continue
        d["texto"] = limpio.get(d["titulo"]) or hablado(d["nota"], d["cortinilla"])
        minimo = (MIN_VIDEO if d["video"] else MIN_ANIMACION if d["animacion"]
                  else MIN_CORTINILLA if d["cortinilla"] else MIN_DIAPO)
        d["segundos"] = max(minimo, len(d["texto"].split()) / PALABRAS_POR_S + 1)
        salida.append(d)
    return salida


def hora(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def subtitulos(diapos):
    """Reparte el texto de cada diapositiva en trozos cortos, en proporción a sus palabras."""
    filas = []
    for d in diapos:
        palabras = d["texto"].split()
        trozos = [" ".join(palabras[k:k + PALABRAS_POR_SUB]) for k in range(0, len(palabras), PALABRAS_POR_SUB)]
        ini, fin = d["inicio"] + 0.4, d["inicio"] + d["segundos"] - 0.4
        paso = (fin - ini) / max(1, len(palabras))
        k = 0
        for trozo in trozos:
            n = len(trozo.split())
            filas.append((ini + k * paso, ini + (k + n) * paso, trozo))
            k += n
    return "\n".join(f"{i}\n{hora(a)} --> {hora(b)}\n{t}\n" for i, (a, b, t) in enumerate(filas, 1))


def efectos(diapos, total, wav):
    """Teclas al teclear cada cortinilla (55 ms por letra, como teclear() de index.html), «aparece» con su título
    y «transicion» en cada cambio de diapositiva; fondo musical suave debajo."""
    ev = []
    for k, d in enumerate(diapos):
        if k:
            ev.append({"t": max(0, d["inicio"] - 0.25), "tipo": "transicion"})
        if d["cortinilla"] and d["comando"]:
            n = len(d["comando"])
            ev.append({"t": d["inicio"] + 0.055, "tipo": "teclas", "texto": d["comando"], "ms_por_letra": 55,
                       "enter": True, "enter_ms": 250})
            ev.append({"t": d["inicio"] + 0.055 * n + 0.35, "tipo": "aparece"})
    pista(ev, total, str(wav))


def grabar(diapos, pg_inicio, pg):
    for d in diapos:
        pg.evaluate(f"go({d['i']})")
        d["inicio"] = time.time() - pg_inicio
        pg.wait_for_timeout(int(d["segundos"] * 1000))


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    tmp = SALIDA / "_tmp_presentacion"
    shutil.rmtree(tmp, ignore_errors=True)
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="msedge", args=NAVEGADOR)
        ctx = nav.new_context(viewport={"width": 1920, "height": 1080}, record_video_dir=str(tmp),
                              record_video_size={"width": 1920, "height": 1080})
        t0 = time.time()
        pg = ctx.new_page()
        pg.goto(HTML.as_uri(), wait_until="load")
        pg.add_style_tag(content="#num,#notas,#indice,#posn,#reloj{display:none!important}*{cursor:none!important}")
        diapos = plan(pg)
        total = sum(d["segundos"] for d in diapos)
        if "--texto" in sys.argv:
            for d in diapos:
                print(f"{d['i'] + 1:>2} {d['segundos']:5.1f}s {d['titulo'][:28]:<28} | {d['texto']}")
            print(f"total: {total / 60:.1f} min")
            ctx.close(); nav.close(); shutil.rmtree(tmp, ignore_errors=True)
            return
        print(f"grabando {len(diapos)} diapositivas, {total / 60:.1f} min (en tiempo real)…", flush=True)
        grabar(diapos, t0, pg)
        pg.wait_for_timeout(2000)            # cola: que la última diapositiva no se corte
        ctx.close(); nav.close()
    recorte = diapos[0]["inicio"]
    for d in diapos:
        d["inicio"] -= recorte
    total = diapos[-1]["inicio"] + diapos[-1]["segundos"] + 1.5   # duración real (go() se retrasa un poco)
    tiempos = [{k: d[k] for k in ("i", "titulo", "inicio", "segundos", "cortinilla", "comando")} for d in diapos]
    (SALIDA / "NexuZ_presentacion_tiempos.json").write_bytes(json.dumps(tiempos, ensure_ascii=False, indent=1).encode("utf-8"))
    srt = SALIDA / "NexuZ_presentacion.srt"
    srt.write_bytes(subtitulos(diapos).encode("utf-8"))
    webm = next(tmp.glob("*.webm"))
    wav = SALIDA / "_efectos_presentacion.wav"
    if "--sin-sonidos" in sys.argv:
        audio = ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    else:
        efectos(diapos, total, wav)
        audio = ["-i", str(wav)]
    limpio = SALIDA / "NexuZ_presentacion_sin_subtitulos.mp4"
    base = ["ffmpeg", "-y", "-loglevel", "error"]
    subprocess.run(base + ["-ss", f"{recorte:.2f}", "-i", str(webm), *audio,
                           "-t", f"{total:.2f}", "-vf", "fps=30", *codec(),
                           "-c:a", "aac", "-shortest", str(limpio)], check=True)   # efectos y fondo (o silencio con --sin-sonidos)
    # el filtro subtitles no acepta 'C:\' en la ruta: ffmpeg corre dentro de SALIDA con nombres cortos
    subprocess.run(base + ["-i", limpio.name, "-vf", f"subtitles={srt.name}:force_style='{ESTILO}'",
                           *codec(), "-c:a", "copy", "NexuZ_presentacion.mp4"],
                   check=True, cwd=SALIDA)
    shutil.rmtree(tmp, ignore_errors=True)
    wav.unlink(missing_ok=True)
    print("listo:", SALIDA / "NexuZ_presentacion.mp4", f"({total / 60:.1f} min)")


if __name__ == "__main__":
    main()

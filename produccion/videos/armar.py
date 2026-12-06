"""Monta un video a partir de un archivo de montaje JSON (piezas en orden + voz + subtítulos opcionales).

Uso: python produccion/videos/armar.py montajes/ep05.json [--regrabar] [--sin-subtitulos]
Detalles en COMO_FUNCIONA.md. Un montaje YAML también sirve si está instalado PyYAML."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import grabar as g

AQUI = Path(__file__).resolve().parent
PROD = AQUI.parent
FUNDIDO = 0.5      # segundos de fundido entre piezas
PALABRAS_POR_S = 2.3   # ritmo de lectura para el .srt aproximado


def cargar_montaje(ruta):
    texto = Path(ruta).read_text(encoding="utf-8")
    if str(ruta).endswith((".yaml", ".yml")):
        import yaml
        return yaml.safe_load(texto)
    return json.loads(texto)


def duracion(archivo):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                        "default=nw=1:nk=1", str(archivo)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def ruta(rel):
    p = Path(rel)
    return p if p.is_absolute() else (AQUI / p).resolve()


def clip_de(pieza, regrabar):
    """Devuelve (mp4_normalizable, duracion_s, fuente) para una pieza."""
    tipo = pieza["tipo"]
    if tipo == "imagen":
        return ruta(pieza["archivo"]), float(pieza.get("duracion", 5)), "imagen"
    if tipo in ("app", "video"):
        archivo = ruta(pieza["archivo"])
        return archivo, duracion(archivo), "video"
    if tipo == "cortinilla":
        html, nombre = PROD / "cortinillas" / f"cortinilla.html?id={pieza['id']}", f"cortinilla_{pieza['id']}"
        fuente = PROD / "cortinillas" / "cortinilla.html"
    elif tipo == "animacion":
        fuente = PROD / "animaciones" / f"{pieza['nombre']}.html"
        html, nombre = fuente, f"animacion_{pieza['nombre']}"
    elif tipo == "recorrido":
        ep = str(pieza["ep"])
        fuente = PROD / "recorrido_codigo" / f"recorrido_{'ejemplo' if ep == 'ejemplo' else 'ep' + ep.zfill(2)}.html"
        if not fuente.exists() or regrabar:   # empaqueta el recorrido (incrusta JSON y código)
            subprocess.run([sys.executable, str(PROD / "recorrido_codigo" / "empaquetar.py"),
                            "ejemplo" if ep == "ejemplo" else ep.zfill(2)], check=True)
        html, nombre = fuente, f"recorrido_{fuente.stem.split('_')[1]}"
    elif tipo == "html":
        fuente = ruta(pieza["archivo"])
        html, nombre = fuente, f"html_{fuente.stem}"
    else:
        raise SystemExit(f"Tipo de pieza desconocido: {tipo}")
    mp4 = AQUI / "clips" / f"{nombre}.mp4"
    if regrabar or not mp4.exists() or mp4.stat().st_mtime < fuente.stat().st_mtime:
        destino = str(html) if "?" not in str(html) else Path(str(html).split("?")[0]).resolve().as_uri() + "?" + str(html).split("?")[1]
        print(f"  grabando {nombre} ...")
        g.grabar(destino, mp4)
    return mp4, duracion(mp4), tipo


def texto_guion(ruta_guion):
    """Texto hablado de un guion: en capítulos, lo que va entre «»; en episodios, los párrafos sin [PANTALLA] ni títulos."""
    t = Path(ruta_guion).read_text(encoding="utf-8")
    citas = re.findall(r"«([^»]+)»", t)
    if "[PANTALLA" not in t and citas:
        return " ".join(c.strip() for c in citas)
    partes = [l.strip() for l in t.splitlines()
              if l.strip() and not l.lstrip().startswith(("#", "[", "|", ">", "```", "Duración"))]
    return " ".join(partes)


def trozos(texto, maximo=84):
    frases = re.split(r"(?<=[.!?…:;])\s+", texto)
    out, actual = [], ""
    for f in frases:
        if actual and len(actual) + len(f) + 1 > maximo:
            out.append(actual)
            actual = ""
        while len(f) > maximo:   # frase muy larga: se parte en una coma o espacio
            corte = max(f.rfind(", ", 0, maximo), f.rfind(" ", 0, maximo))
            out.append((actual + " " + f[:corte]).strip())
            actual, f = "", f[corte:].lstrip(", ")
        actual = (actual + " " + f).strip()
    if actual:
        out.append(actual)
    return out


def marca(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def en_dos_lineas(c):
    if len(c) <= 42:
        return c
    corte = c.rfind(" ", 0, len(c) // 2 + 8)
    return c if corte < 0 else c[:corte] + chr(10) + c[corte + 1:]


def srt_aproximado(texto, total_s, destino, max_palabras=None):
    """Reparte el texto en la duración total en proporción a su longitud (APROXIMADO: no está sincronizado con la voz)."""
    if max_palabras:
        texto = " ".join(texto.split()[:max_palabras])
    cortes = trozos(texto)
    peso = sum(len(c) for c in cortes) or 1
    t, lineas = 0.0, []
    for i, c in enumerate(cortes, 1):
        d = total_s * len(c) / peso
        mitad = en_dos_lineas(c)
        lineas.append(f"{i}\n{marca(t)} --> {marca(t + d - 0.05)}\n{mitad}\n")
        t += d
    Path(destino).write_text("\n".join(lineas), encoding="utf-8", newline="\n")


def armar(ruta_montaje, regrabar=False, con_subtitulos=True):
    m = cargar_montaje(ruta_montaje)
    mid = m["id"]
    print(f"Montaje {mid}: {len(m['piezas'])} piezas")
    clips = [clip_de(p, regrabar) for p in m["piezas"]]
    ds = [c[1] for c in clips]
    largo = sum(ds) - FUNDIDO * (len(ds) - 1)
    voz = ruta(m["voz"]) if m.get("voz") and ruta(m["voz"]).exists() else None
    total = max(largo, duracion(voz) + 0.5) if voz else largo

    # subtítulos: el .srt real manda; si no, uno aproximado del guion
    srt = None
    if con_subtitulos:
        real = ruta(m["subtitulos"]) if m.get("subtitulos") else None
        if real and real.exists():
            srt = real
            print(f"  subtítulos: {srt.name}")
        elif m.get("guion"):
            srt = AQUI / "subtitulos" / f"{mid}.aprox.srt"
            srt_aproximado(texto_guion(PROD.parent / m["guion"]), total, srt,
                           m.get("guion_palabras") or (int(total * PALABRAS_POR_S) if m.get("guion_recortado") else None))
            print(f"  subtítulos APROXIMADOS (repartidos por longitud, sin sincronizar con voz): {srt.name}")

    # grafo de ffmpeg
    cmd, filtros = ["ffmpeg", "-y", "-loglevel", "error"], []
    for (archivo, d, fuente) in clips:
        cmd += (["-loop", "1", "-t", f"{d}"] if fuente == "imagen" else []) + ["-i", str(archivo)]
    for i in range(len(clips)):
        filtros.append(f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,"
                       f"fps=30,setsar=1,format=yuv420p,settb=AVTB[v{i}]")
    ultimo, acumulado = "v0", ds[0]
    for i in range(1, len(clips)):
        filtros.append(f"[{ultimo}][v{i}]xfade=transition=fade:duration={FUNDIDO}:offset={acumulado - FUNDIDO:.3f}[x{i}]")
        ultimo, acumulado = f"x{i}", acumulado + ds[i] - FUNDIDO
    if total > largo:   # la voz es más larga: se congela el último cuadro
        filtros.append(f"[{ultimo}]tpad=stop_mode=clone:stop_duration={total - largo + 0.1:.2f}[vt]")
        ultimo = "vt"
    cwd = None
    if srt:
        cwd = srt.parent
        estilo = "FontName=Arial,FontSize=14,Outline=1,BorderStyle=3,BackColour=&H99000000,MarginV=40"
        filtros.append(f"[{ultimo}]subtitles={srt.name}:force_style='{estilo}'[vs]")
        ultimo = "vs"
    n = len(clips)
    if voz:
        cmd += ["-i", str(voz)]
        filtros.append(f"[{n}:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad[a]")
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        filtros.append(f"[{n}:a]anull[a]")
    salida = ruta(m.get("salida", f"salida/{mid}.mp4"))
    salida.parent.mkdir(parents=True, exist_ok=True)
    cmd += ["-filter_complex", ";".join(filtros), "-map", f"[{ultimo}]", "-map", "[a]", "-t", f"{total:.2f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(salida)]
    # el filtro subtitles recibe solo el nombre del archivo (los ':' de C:\ lo rompen): ffmpeg corre en su carpeta
    subprocess.run(cmd, check=True, cwd=cwd)
    print(f"Listo: {salida}  ({duracion(salida):.1f} s)")
    return salida


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("montaje")
    ap.add_argument("--regrabar", action="store_true")
    ap.add_argument("--sin-subtitulos", action="store_true")
    a = ap.parse_args()
    armar(ruta(a.montaje) if not Path(a.montaje).exists() else Path(a.montaje).resolve(),
          a.regrabar, not a.sin_subtitulos)

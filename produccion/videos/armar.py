"""Monta un video a partir de un archivo de montaje JSON (piezas en orden + voz + subtítulos opcionales).

Uso: python produccion/videos/armar.py montajes/ep05.json [--regrabar] [--sin-subtitulos] [--sin-sonidos]
Detalles en COMO_FUNCIONA.md. Un montaje YAML también sirve si está instalado PyYAML."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

import grabar as g
import sonidos
from gpu import codec   # H.264 por hardware (Quick Sync de la GPU Intel) o libx264 si no hay

AQUI = Path(__file__).resolve().parent
PROD = AQUI.parent
FUNDIDO = 0.5      # segundos de fundido entre piezas
PALABRAS_POR_S = 2.3   # ritmo de lectura para el .srt aproximado
FONDO_DB = {"sin_voz": -30, "con_voz": -36}     # nivel RMS de la cama musical (dBFS)
EFECTOS_DB = {"sin_voz": 0, "con_voz": -6}      # ajuste de teclas/transiciones/apariciones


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


def inicios(ds):
    """Segundo en que empieza cada pieza en el video final (cada fundido traslapa FUNDIDO s)."""
    return [sum(ds[:i]) - FUNDIDO * i for i in range(len(ds))]


def tiempos_cortinilla():
    """Lee el objeto T (ms) de cortinilla.html: inicio, tecla, pausa, aparece, sostiene, desvanece."""
    html = (PROD / "cortinillas" / "cortinilla.html").read_text(encoding="utf-8")
    cuerpo = re.search(r"var T = \{([^}]*)\}", html).group(1)
    return {k: float(v) for k, v in re.findall(r"(\w+)\s*:\s*([\d.]+)", cuerpo)}


def medir_cortinilla(mp4, letras):
    """Mide en el clip grabado (s): (primera letra, segundos por letra, inicio del título), o None si no se puede.
    Hace falta porque grabar.py recorta el arranque de la página y, con la máquina ocupada, los setTimeout se atrasan.
    Geometría de cortinilla.html a 1920 px: el texto empieza en x=160, cada letra avanza 32.4 px (54 px × 0.6),
    el cursor mide 4+30 px y es un bloque lleno (así se distingue de las letras)."""
    W, H, FPS = 480, 270, 30   # se analiza a 1/4 de resolución
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-t", "10", "-i", str(mp4), "-vf", f"scale={W}:{H},fps={FPS}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    datos, tam = r.stdout, W * H * 3
    escritas, titulo = [], None
    for k in range(len(datos) // tam):
        f = np.frombuffer(datos, np.uint8, tam, k * tam).reshape(H, W, 3).astype(np.int16)
        R, G, B = f[..., 0], f[..., 1], f[..., 2]
        if ((R > 50) & (abs(R - G) < 20) & (abs(G - B) < 20)).sum() > 30:   # el título blanco empieza a verse
            titulo = k
            break
        verde = (G > 150) & (R < 120) & (B < 150)
        cols = np.nonzero(verde.any(0))[0]
        if not len(cols):
            escritas.append(0)
            continue
        x, cursor = cols[-1] * 4, verde[:, max(cols[-1] - 2, 0)].sum() >= 10
        escritas.append(round((x - 194) / 32.4) if cursor else round((x + 4 - 160) / 32.4))
    if titulo is None or not escritas:
        return None
    n = np.minimum(np.maximum.accumulate(escritas), letras)
    fin = int(np.argmax(n >= letras)) if n[-1] >= letras else None
    if fin is None:
        return None
    ini = int(np.argmax(n >= 1))
    paso = (fin - ini) / FPS / max(letras - 1, 1)
    if n[0] > 1 or not 0.03 <= paso <= 0.15:   # empezó antes del clip o se grabó a saltos: paso nominal
        paso = None
    return fin / FPS, paso, titulo / FPS


def eventos_sonido(piezas, clips):
    """Teclas y «aparece» sincronizados con cada cortinilla; «transicion» en cada fundido."""
    T = tiempos_cortinilla()
    textos = {c["id"]: c["comando"] for c in
              json.loads((PROD / "cortinillas" / "cortinillas.json").read_text(encoding="utf-8"))}
    t0s = inicios([c[1] for c in clips])
    eventos = []
    for pieza, clip, t0 in zip(piezas, clips, t0s):
        if pieza["tipo"] != "cortinilla" or pieza["id"] not in textos:
            continue
        com = textos[pieza["id"]]
        # tiempos nominales de cortinilla.html (ms -> s)
        paso, primera = T["tecla"] / 1000, T["inicio"] / 1000
        titulo = primera + len(com) * paso + T["pausa"] / 1000
        medido = medir_cortinilla(clip[0], len(com))
        if medido:   # lo medido en el clip manda; el paso nominal queda si no se pudo medir
            fin, paso_medido, titulo = medido
            paso = paso_medido or paso
            primera = fin - (len(com) - 1) * paso
        ultima = primera + (len(com) - 1) * paso
        if primera < 0:   # las letras tecleadas antes de que empezara el clip no suenan
            saltar = int(np.ceil(-primera / paso - 1e-9))
            com, primera = com[saltar:], primera + saltar * paso
        enter = max(ultima + 0.08, titulo - 0.15)   # Enter justo antes de que aparezca el título
        eventos.append({"t": t0 + primera, "tipo": "teclas", "texto": com, "ms_por_letra": paso * 1000,
                        "enter_ms": (enter - ultima) * 1000})
        eventos.append({"t": t0 + titulo, "tipo": "aparece"})
        print(f"  cortinilla {pieza['id']}: {'medida en el clip' if medido else 'tiempos nominales'}, "
              f"letras {primera:.2f}-{ultima:.2f} s cada {paso * 1000:.0f} ms, título {titulo:.2f} s")
    for t0 in t0s[1:]:
        eventos.append({"t": t0 + FUNDIDO / 2 - 0.36, "tipo": "transicion"})   # pico del whoosh a mitad del fundido
    return eventos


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


def armar(ruta_montaje, regrabar=False, con_subtitulos=True, con_sonidos=True):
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
    salida = ruta(m.get("salida", f"salida/{mid}.mp4"))
    salida.parent.mkdir(parents=True, exist_ok=True)
    efectos = None
    if con_sonidos:   # pista de efectos + fondo (más baja si hay voz)
        modo = "con_voz" if voz else "sin_voz"
        efectos = sonidos.pista(eventos_sonido(m["piezas"], clips), total, salida.with_suffix(".efectos.wav"),
                                volumen_fondo_db=FONDO_DB[modo], efectos_db=EFECTOS_DB[modo], semilla=mid)
        print(f"  sonidos: efectos y fondo ({modo})")
    if voz and efectos:
        cmd += ["-i", str(efectos), "-i", str(voz)]
        filtros.append(f"[{n + 1}:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad[vz];"
                       f"[{n}:a][vz]amix=inputs=2:duration=first:normalize=0[a]")
    elif voz:
        cmd += ["-i", str(voz)]
        filtros.append(f"[{n}:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad[a]")
    elif efectos:
        cmd += ["-i", str(efectos)]
        filtros.append(f"[{n}:a]anull[a]")
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        filtros.append(f"[{n}:a]anull[a]")
    cmd += ["-filter_complex", ";".join(filtros), "-map", f"[{ultimo}]", "-map", "[a]", "-t", f"{total:.2f}",
            *codec(), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(salida)]
    # el filtro subtitles recibe solo el nombre del archivo (los ':' de C:\ lo rompen): ffmpeg corre en su carpeta
    try:
        subprocess.run(cmd, check=True, cwd=cwd)
    finally:
        if efectos:
            efectos.unlink(missing_ok=True)
    print(f"Listo: {salida}  ({duracion(salida):.1f} s)")
    return salida


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("montaje")
    ap.add_argument("--regrabar", action="store_true")
    ap.add_argument("--sin-subtitulos", action="store_true")
    ap.add_argument("--sin-sonidos", action="store_true", help="sin efectos ni fondo (silencio o solo la voz)")
    a = ap.parse_args()
    armar(ruta(a.montaje) if not Path(a.montaje).exists() else Path(a.montaje).resolve(),
          a.regrabar, not a.sin_subtitulos, not a.sin_sonidos)

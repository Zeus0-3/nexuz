# Videos: grabar y montar

Dos scripts (Python del sistema con Playwright y Edge; `ffmpeg` y `ffprobe` en el PATH). Todo se corre desde cualquier carpeta.

## Archivos
- `grabar.py`: graba un HTML local a .mp4 (1920×1080, H.264, 30 fps). Espera la duración que la página expone
  (`CORTINILLA_MS`, `ANIM_DURACION_MS` o `RECORRIDO_MS`); si no expone ninguna, usa `--ms`.
  `python produccion/videos/grabar.py produccion/animaciones/tfidf.html salida.mp4`
- `armar.py`: lee un montaje y saca el video final. `python produccion/videos/armar.py produccion/videos/montajes/ep05.json`
- `montajes/`: `cap0`…`cap6` (presentación), `ep00`…`ep18` (curso), `prueba.json` y `plantilla.json`.
- `voz/` (aquí pones `ep05.m4a`), `subtitulos/` (`ep05.srt` real; los aproximados salen como `*.aprox.srt`),
  `clips/` (piezas ya grabadas, caché), `salida/` (videos finales). Los .mp4/.webm/.m4a/.srt no van a git.

## Video de la presentación completa
`python produccion/videos/video_presentacion.py [--texto]` graba `presentacion/NexuZ_presentacion.html` diapositiva por
diapositiva (≈9.5 min, tiempo real) y saca en `salida/`: `NexuZ_presentacion.mp4` (subtítulos quemados),
`NexuZ_presentacion_sin_subtitulos.mp4` (pista de silencio, para montar la voz) y `NexuZ_presentacion.srt`.
- Texto y duración de cada diapositiva: `presentacion/guion/hablado.json` (lo que se dice, sin indicaciones de escena).
  Zeus puede leerlo tal cual para grabar su voz encima del video.
- Ajustes arriba del script: `PALABRAS_POR_S`, mínimos por tipo de diapositiva, `OMITIR`, `ESTILO` de subtítulos.
- Rehacer cuando haya resultados: `python presentacion/armar.py` y luego este script.

## Episodios sin voz
Los subtítulos aproximados tapan el código y no van sincronizados: los episodios se arman con `--sin-subtitulos`
hasta que exista la voz real (`python produccion/videos/armar.py produccion/videos/montajes/ep05.json --sin-subtitulos`).

## Formato del montaje (JSON; YAML también si está PyYAML, que hoy no está instalado)
Campos: `id`, `salida`, `voz` (opcional), `subtitulos` (opcional), `guion` (ruta desde la raíz del repo, para el .srt aproximado),
`piezas` (en orden). Las rutas relativas cuentan desde `produccion/videos/`. Tipos de pieza:
| tipo | campos | qué graba |
|---|---|---|
| `cortinilla` | `id` (cap0…, ep05…) | `cortinillas/cortinilla.html?id=…` |
| `recorrido` | `ep` (`"05"` o `"ejemplo"`) | `recorrido_codigo/recorrido_epNN.html` (lo empaqueta si falta) |
| `animacion` | `nombre` (tfidf, kmeans, rocchio, mmr, flujo) | `animaciones/<nombre>.html` |
| `html` | `archivo` | cualquier HTML local con duración expuesta |
| `app` / `video` | `archivo` | un video ya grabado (p. ej. de `python pruebas/recorrido_app.py "<pregunta>" --video --lento`) |
| `imagen` | `archivo`, `duracion` (s) | imagen fija |

## Qué hace armar.py
1. Graba cada pieza a `clips/` (si ya existe y la fuente no cambió, la reutiliza; `--regrabar` fuerza).
2. Las une con fundidos de 0.5 s (`FUNDIDO`).
3. Voz: si existe el archivo de `voz`, la normaliza (loudnorm, -16 LUFS) y, si es más larga que el video, congela el último cuadro.
   Si no existe, deja una pista de silencio.
4. Subtítulos: si existe el `.srt` indicado en `subtitulos`, lo quema. Si no, y hay `guion`, genera `subtitulos/<id>.aprox.srt`
   **APROXIMADO**: reparte el texto del guion (lo que va entre «» en capítulos; párrafos sin `[PANTALLA]` en episodios)
   en proporción a su longitud sobre la duración total; no está sincronizado con una voz real. Con voz real, grábala
   primero y luego haz el `.srt` bueno (o ajusta el aproximado). `--sin-subtitulos` los omite.
   `"guion_recortado": true` (solo en pruebas) usa solo las primeras palabras que caben en el video.

## Qué se configura
- `FUNDIDO` y `PALABRAS_POR_S` al inicio de `armar.py`; estilo de subtítulos en la variable `estilo` de `armar()`.
- `HOLGURA_MS` en `grabar.py` (cola tras la duración de la página).

## Notas [probado 5-dic-2026]
- `prueba.json` (cortinilla ep05 + recorrido ep05 + animación tfidf): 385.6 s. El recorrido de ep05 dura ~5 min y grabarlo toma el mismo tiempo en tiempo real; todo el montaje tardó ~9.5 min.
- Grabar es en tiempo real: un episodio completo tarda lo que dura. Las piezas quedan en caché.
- Los montajes `cap0`, `cap1`, `cap5` solo llevan cortinilla; `cap4` usa `presentacion/assets/demo.mp4` (video de la app). Faltan por decidir las diapositivas de cada capítulo. [supuesto]
- Los montajes `ep*` agregan una animación solo donde el tema coincide (ep05 tfidf, ep06 kmeans, ep09 rocchio, ep10 mmr, ep11 flujo). [supuesto]
- El filtro de subtítulos corre ffmpeg dentro de `subtitulos/` y usa la fuente Arial del sistema.

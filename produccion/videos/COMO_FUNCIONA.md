# Videos: grabar y montar

Dos scripts (Python del sistema con Playwright y Edge; `ffmpeg` y `ffprobe` en el PATH). Todo se corre desde cualquier carpeta.

## Archivos
- `grabar.py`: graba un HTML local a .mp4 (1920×1080, H.264, 30 fps). Espera la duración que la página expone
  (`CORTINILLA_MS`, `ANIM_DURACION_MS` o `RECORRIDO_MS`); si no expone ninguna, usa `--ms`.
  `python produccion/videos/grabar.py produccion/animaciones/tfidf.html salida.mp4`
- `armar.py`: lee un montaje y saca el video final. `python produccion/videos/armar.py produccion/videos/montajes/ep05.json`
  Banderas: `--regrabar`, `--sin-subtitulos`, `--sin-sonidos` (comportamiento anterior: silencio o solo la voz).
- `sonidos.py`: `pista(eventos, duracion_s, salida_wav, fondo=True, volumen_fondo_db=-30)` mezcla con numpy la pista de
  efectos (teclas, «transicion», «aparece») y la cama musical en bucle. Los sonidos están en `../sonidos/` (ver su COMO_FUNCIONA.md).
- `gpu.py` (del director): `codec()` da los argumentos de ffmpeg para H.264 por hardware; armar.py y grabar.py lo usan.
- `montajes/`: `cap0`…`cap6` (presentación), `ep00`…`ep18` (curso), `prueba.json`, `prueba_sonido.json` y `plantilla.json`.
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
   Si no existe, deja la pista de sonidos (paso 5) o, con `--sin-sonidos`, silencio.
4. Subtítulos: si existe el `.srt` indicado en `subtitulos`, lo quema. Si no, y hay `guion`, genera `subtitulos/<id>.aprox.srt`
   **APROXIMADO**: reparte el texto del guion (lo que va entre «» en capítulos; párrafos sin `[PANTALLA]` en episodios)
   en proporción a su longitud sobre la duración total; no está sincronizado con una voz real. Con voz real, grábala
   primero y luego haz el `.srt` bueno (o ajusta el aproximado). `--sin-subtitulos` los omite.
   `"guion_recortado": true` (solo en pruebas) usa solo las primeras palabras que caben en el video.
5. Sonidos (si no pasas `--sin-sonidos`): calcula cuándo empieza cada pieza en el video final
   (`inicio_i = suma de duraciones anteriores - FUNDIDO × i`) y arma los eventos:
   - cortinilla: el texto sale de `cortinillas/cortinillas.json` (`comando` por `id`) y los tiempos nominales del objeto `T`
     de `cortinillas/cortinilla.html` (hoy `inicio` 500, `tecla` 55, `pausa` 500 ms: letra k en `0.5 + k × 0.055` s,
     título en `0.5 + letras × 0.055 + 0.5` s). Pero el clip grabado no los respeta: `grabar.py` recorta el arranque de la
     página (las letras empiezan en ~0 s, no en 0.5) y, con la máquina ocupada, los `setTimeout` se atrasan (ep05 quedó
     en 64 ms por letra). Por eso `medir_cortinilla()` analiza el clip (1/4 de resolución): posición del cursor verde →
     letras escritas en cada cuadro, y primer cuadro con blanco → título. Con eso coloca la primera y la última letra,
     el paso real, el Enter 150 ms antes del título y «aparece» al empezar el título. Si el tecleo empezó antes del clip
     o se grabó a saltos, usa el paso nominal anclado a la última letra; si no puede medir, usa los tiempos nominales.
   - «transicion» en cada fundido, con el pico del whoosh a la mitad del fundido;
   - fondo en todo el video, con entrada (2 s) y salida (3 s) graduales.
   Sin voz: fondo a -30 dBFS RMS y efectos a su volumen. Con voz: fondo a -36 dBFS y efectos 6 dB más bajos, mezclados
   debajo de la voz normalizada (`amix` sin normalizar). La pista temporal `salida/<id>.efectos.wav` se borra al terminar.
6. Codifica el video con `gpu.codec()` (Quick Sync de la GPU Intel; si no abre, NVENC o libx264) y el audio en AAC 192k.

## Qué se configura
- `FUNDIDO` y `PALABRAS_POR_S` al inicio de `armar.py`; estilo de subtítulos en la variable `estilo` de `armar()`.
- `FONDO_DB` y `EFECTOS_DB` (sin voz / con voz) al inicio de `armar.py`; `GANANCIA_DB` por efecto en `sonidos.py`.
- `HOLGURA_MS` en `grabar.py` (cola tras la duración de la página).

## Notas [probado 5-dic-2026]
- `prueba.json` (cortinilla ep05 + recorrido ep05 + animación tfidf): 385.6 s. El recorrido de ep05 dura ~5 min y grabarlo toma el mismo tiempo en tiempo real; todo el montaje tardó ~9.5 min.
- [probado 6-dic-2026] Ya no se graba en tiempo real: cortinillas y animaciones van cuadro por cuadro con reloj virtual (`grabar.py`) y los recorridos con `recorrido_cuadros.py`. Los 19 recorridos (175 min de video) salieron en 31 min con 4 hilos; las 24 cortinillas y animaciones en ~6 min con 6 grabadores; el montaje de los 19 episodios con sonido (3 a la vez) en ~61 min. Total de los 19 episodios: 2.9 h de video. Las piezas quedan en caché.
- Los montajes `cap0`, `cap1`, `cap5` solo llevan cortinilla; `cap4` usa `presentacion/assets/demo.mp4` (video de la app). Faltan por decidir las diapositivas de cada capítulo. [supuesto]
- Los montajes `ep*` agregan una animación solo donde el tema coincide (ep05 tfidf, ep06 kmeans, ep09 rocchio, ep10 mmr, ep11 flujo). [supuesto]
- El filtro de subtítulos corre ffmpeg dentro de `subtitulos/` y usa la fuente Arial del sistema.

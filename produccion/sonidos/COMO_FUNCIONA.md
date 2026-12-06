# Sonidos de los videos

Efectos sintetizados con numpy en `generar.py` (nada descargado: son de autoría propia, CC BY-SA 4.0 como el resto
de los contenidos). Todos son WAV de 48 kHz, estéreo, 16 bit, con pico de -3 dBFS y rampas cortas en los bordes
para que no haya clics digitales.

## Qué hay
| archivo | qué es | cómo se hace |
|---|---|---|
| `tecla_1.wav` … `tecla_4.wav` | clic suave de teclado mecánico (0.16 s) | chasquido de ruido agudo + cuerpo grave amortiguado + traqueteo, y un segundo golpe más débil cuando la tecla regresa; cada variante cambia tono, retorno y paneo |
| `enter.wav` | tecla Enter, más grave (0.28 s) | lo mismo con cuerpo de 150 Hz, golpe del estabilizador y retorno más tardío |
| `transicion.wav` | «whoosh» suave (0.7 s, pico a 0.36 s) | ruido por un filtro pasabanda que sube de 350 a 2600 Hz, paneo de izquierda a derecha |
| `aparece.wav` | brillo corto para el título (1 s) | «pop» grave con caída de tono + arpegio La-Mi-La (880, 1318.5, 1760 Hz) que se apaga |
| `fondo.wav` | cama musical ambiental (72 s, en bucle) | pad de 8 acordes de 9 s en La menor (Am9, Fmaj7, C(add9), G6, Am7, Fmaj9, Cmaj7, Em7) con cruces de 3 s y reverberación; todo se suma de forma circular, así el final empalma con el inicio sin salto |

## Cómo se regeneran
`python produccion/sonidos/generar.py` (Python del sistema con numpy; tarda un par de minutos por el fondo).
Los `.wav` no van a git (`*.wav` está en `.gitignore`): `produccion/videos/sonidos.py` corre `generar.py` solo si
falta alguno. La semilla es fija, así que siempre salen iguales.

## Qué se ajusta
- En `generar.py`: `PICO_DB`, las `variantes` de tecla (tono grave, brillo, ms del retorno, paneo), `ACORDES`
  (notas MIDI), duración por acorde y cruce en `fondo()`, barrido y largo en `transicion()`.
- En `produccion/videos/sonidos.py`: `GANANCIA_DB` (volumen de cada efecto en la mezcla), `FONDO_ENTRA_S` y
  `FONDO_SALE_S` (entrada y salida graduales del fondo).
- En `produccion/videos/armar.py`: `FONDO_DB` y `EFECTOS_DB` (sin voz / con voz).

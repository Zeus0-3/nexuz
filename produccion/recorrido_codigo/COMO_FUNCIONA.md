# Recorrido de código (motor de video)

Pantalla de 1920×1080 (se escala sola): código a la izquierda con números de línea, resaltado simple y la
línea actual iluminada; a la derecha «Qué hace», «Para qué sirve» y «Resultado». Avanza solo y con flechas.

## Archivos
- `recorrido.html`: el motor (sin librerías externas; fuentes y colores de la app, `../../web/fuentes/`).
- `empaquetar.py`: genera `recorrido_epNN.html` con el JSON y el código incrustados (necesario con `file://`).
- `ejemplo/explicaciones.json`: ejemplo sobre `v3/aprender.py` (`rocchio`), con líneas reales.
- `probar.py`: prueba con Playwright + Edge; deja capturas en `capturas/`.

## Cómo se corre
```
python produccion/recorrido_codigo/empaquetar.py 05        # o: ejemplo | todos
```
Abre `recorrido_ep05.html`. Lee `produccion/tutorial/ep05/explicaciones.json` (esquema en `REGLAS_AGENTES.md`).
- El código sale de la etiqueta git **`v1.0-codigo`** (la versión que citan los episodios), no del archivo actual.
- Cada bloque puede traer su propio `"archivo"` (episodios de varios archivos, p. ej. ep11 `sesion.py` + `flujo.py`);
  si falta, se deduce buscando dónde coinciden sus líneas y se guarda en el JSON. El motor cambia de archivo al cambiar de bloque.
- Avisa si el `codigo` de un paso no coincide con la línea real [probado 6-dic: 0 avisos en los 19 episodios].
Sin empaquetar también funciona servido por HTTP (`?ep=05`), pero no por `file://`.

## Qué se configura (parámetros de la URL)
- `?ms=7000`: milisegundos fijos por paso (por defecto: según el texto, entre 5 y 9 s).
- `?portada=6000`: duración de la portada con el título (por defecto 6 s).
- `?paso=N`: muestra el paso N fijo y en pausa (`-1` = portada); sirve para capturas.
- `?json=ruta`: otro JSON (solo por HTTP).
- Teclas: → siguiente, ← anterior, espacio pausa, Inicio/Fin.

## Para el grabador
- `window.RECORRIDO_LISTO` pasa a `true` cuando ya arrancó.
- `window.RECORRIDO_MS` es la duración total (portada + pasos) en ms; `RECORRIDO_PASOS` el número de pasos.
- `window.RECORRIDO_FIN` pasa a `true` al terminar.

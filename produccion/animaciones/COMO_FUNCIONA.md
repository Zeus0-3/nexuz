# Animaciones (COMO_FUNCIONA)

HTML autocontenidos de 1920x1080 para videos y presentación. Capturas en `capturas/`.

## kmeans
- Archivo: `kmeans.html` (un solo HTML; fuentes de `../../web/fuentes/`). Dura 34 s [probado], arranca sola.
- `?pausa=1` muestra el último cuadro (con el recuadro de silhouette) y `window.ANIM_DURACION_MS` da la duración. `?t=<ms>` dibuja un instante (para capturas).
- Datos: los 100 puntos de `web/demo/20261205-214516/enfoque.json` (campo `puntos`, geotermia) van incrustados; solo se usan x e y. Cada eje se normaliza por separado al recuadro.
- K-means real en JS: k = 3 (fijo, solo ilustrativo; la sesión real eligió 6 por silhouette), centros iniciales con semilla fija, itera hasta que ninguna etiqueta cambia.
- Ajustes arriba del script: `K`, semilla `s`, tiempos `T_PUNTOS`, `T_CENTROS`, `T_FIN`. El texto de silhouette es genérico, sin números.
- Capturas: `capturas/kmeans_1.png` a `kmeans_3.png` (Playwright, `channel="msedge"`).

## flujo
- Archivo: `flujo.html` (un solo HTML; fuentes de `../../web/fuentes/`). Dura 27.1 s [probado], arranca sola.
- Muestra los 6 pasos (Pregunta, Búsqueda, Enfoque, Tarjetas, Mapa, Exportar) sobre una línea de tiempo que se dibuja, y al final la frase «NexuZ filtra y acerca, no juzga.»
- `?pausa=1` queda en el último cuadro; `?t=<ms>` dibuja un instante; `window.ANIM_DURACION_MS` da la duración.
- Ajustes arriba del script: lista `PASOS` (texto y color de cada paso) y tiempos `T0`, `PASO`. Sin datos ni cifras de resultados.
- Capturas: `capturas/flujo_1.png` a `flujo_3.png` (Playwright, `channel="msedge"`).

## rocchio

- Archivo: `rocchio.html` (autocontenido; fuentes de `../../web/fuentes/`). Lienzo 1920×1080 escalado a la ventana, ~32 s, arranca sola.
- Muestra: flecha de la consulta q, tarjetas verdes («me lo quedo») y rojas («basura»), medias de cada grupo, empujones punteados y la flecha nueva q'. Fórmula `q' = α·q + β·media(dejados) − γ·media(tirados)`.
- Valores: `ALFA=1, BETA=0.75, GAMMA=0.15` al inicio del script (los de `v3/aprender.py`). El plano es de juguete (puntos fijos `Q`, `VERDES`, `ROJAS`); q' se calcula con la fórmula, no está dibujada a mano. No se aplica el recorte de negativos porque todos los puntos quedan en el cuadrante positivo.
- Tiempos: `DUR`, `PASOS` (textos) y `FORM` (líneas de fórmula), en milisegundos.
- `?pausa=1`: queda en el último cuadro y `window.ANIM_DURACION_MS` da la duración. `window.dibujaEn(ms)` dibuja un instante (para capturas).
- Capturas de prueba: `capturas/rocchio_1..3.png` (Playwright + Edge).

## tfidf

`tfidf.html` — TF-IDF como tabla de 4 documentos × 6 palabras; 34 s, arranca sola.

- **Cómo se corre:** abrir el archivo en el navegador (escala sola a la ventana, lienzo 1920×1080). Con `?pausa=1` queda en el último cuadro y expone `window.ANIM_DURACION_MS` (34000). Para capturas intermedias: `ANIM_RENDER(ms)`.
- **Datos [probado]:** salen de la caché de geotermia (`datos/cache/877f4b34…json`, 100 registros): títulos 6, 12, 9 y 13 de la lista (índices 5, 11, 8 y 12). TF = conteo de la palabra en título + resumen (minúsculas, sin lematizar); df = en cuántos de los 100 documentos aparece; IDF = ln((1+N)/(1+df)) + 1 (fórmula suavizada de scikit-learn [doc]).
- **Simplificación [supuesto]:** la app usa `sublinear_tf`, bigramas y `min_df=2`; aquí se usa conteo crudo para que se entienda. Los números son de este ejemplo, no resultados de evaluación.
- **Qué se configura:** el objeto `D` al inicio del script (palabras, títulos, `tf`, `df`, `idf`), tiempos en `render(t)` y `DUR`. Tamaño de círculo: área proporcional a TF (fase 1) y a TF×IDF/4.92 (fase 2; escala relativa al IDF más alto).
- **Fuentes:** `@font-face` a `../../web/fuentes/`. Capturas en `capturas/tfidf_N.png`.

## mmr
- Archivo: `mmr.html` (un solo HTML; fuentes de `../../web/fuentes/`). Dura 31.8 s [probado], arranca sola.
- `?pausa=1` muestra el último cuadro (lista final) y `window.ANIM_DURACION_MS` da la duración. `?t=<ms>` dibuja un instante (para capturas).
- Datos: 6 candidatos con relevancias y parecidos **inventados a propósito** (el letrero lo dice en pantalla); no son datos medidos.
- La regla es la de `v3/aprender.py`: puntaje = λ·relevancia − (1−λ)·parecido_máx con λ = 0.7; el JS la calcula en cada ronda (4 rondas: elige A, C, E, F; B y D bajan por parecerse a A y a C).
- Ajustes arriba del script: `LAMBDA`, `REL`, `S` (matriz de parecidos), `RONDAS`, tiempos `T_INI`, `T_R`, `T_FIN`. Si cambias números, revisa el texto de la lista final.
- Capturas: `capturas/mmr_1.png` a `mmr_3.png` (Playwright, `channel="msedge"`).

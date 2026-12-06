# Decisiones de Zeus (textuales o resumidas) y supuestos de Claude

Marcas: **[zeus]** lo decidió Zeus · **[supuesto]** lo decidió Claude mientras Zeus no estaba (se puede cambiar).

## 5 dic 2026
- [zeus] Claude escribe borradores (informe, libros, guiones); Zeus corrige.
- [zeus] Repo GitHub con app local + demo y libros en GitHub Pages. Se sube solo cuando Zeus confirme.
- [zeus] Python (backend) + HTML/CSS/JavaScript (frontend). Nada de Java.
- [zeus] Licencias GPL-3.0 (código) y CC BY-SA 4.0 (libros, videos, figuras).
- [zeus] Voz de los videos: Zeus leyendo guiones.
- [zeus] Informe aparte (Quarto, 10–14 pp.) con piezas compartidas con los libros.
- [zeus] Videos de YouTube = curso «NexuZ desde cero» para quien no sabe programar: intro a cada
  tecnología y cada línea de código con qué hace, para qué sirve y qué resultado da.
- [zeus] Orquestar muchos agentes: Opus coordina, Sonnet trabaja.
- [zeus] 5 temas de evaluación con su evaluador: geotermia EAHE (amigo), eólica (otra persona),
  disconfort térmico de la base de conocimiento (otra persona), IA (Zeus), secado solar de pigmentos (otra persona).
- [zeus] «Vuelvo luego, tú decide y construye».

## Supuestos de Claude (5 dic, Zeus ausente) — revisar al volver
- [supuesto] Consultas de evaluación: ver `evaluacion/temas.json` (se cambian ahí y se regeneran los pozos).
- [supuesto] Para el pozo de evaluación se usa el enfoque general (la pregunta tal cual, sin acotar a un grupo),
  para no sesgar al evaluador con una elección que no hizo.
- [supuesto] Nada se publica en GitHub ni se manda a evaluadores sin Zeus.

## 6-dic-2026 · Cambios a la app después de congelar (`v1.0-codigo`)
- [supuesto] La etiqueta `v1.0-codigo` sigue siendo la que citan los tutoriales (`empaquetar.py` lee de ella).
  En `main` la app puede mejorar; cada cambio queda anotado aquí.
- Guía interactiva de la demo: `web/guia.js` y `web/guia.css` (2 líneas añadidas al final de `web/index.html`).
- `web/app.js`: el grafo apaga su física al estabilizarse (antes los nodos podían salirse del cuadro) y las flechas
  de las tarjetas ya no desplazan la página. Reportado por el agente de la guía.

# Evaluación a ciegas (5 temas, 5 evaluadores)

1. Los temas y consultas están en `temas.json` (cámbialos ahí).
2. `python -m evaluacion.pozos` busca cada tema (unos 100 artículos), junta el top 10 de los tres sistemas
   (palabras clave, orden de OpenAlex y NexuZ), lo revuelve y genera `calificar_<clave>.html`.
   No dice qué sistema trajo cada artículo.
3. Manda a cada evaluador **su** archivo `calificar_<clave>.html` (WhatsApp o correo). Se abre con doble clic,
   no necesita internet ni instalar nada; guarda el avance si se cierra. Al final descarga `respuestas_<clave>.csv`.
4. Pon los CSV que te regresen en `evaluacion/respuestas/` y corre `python -m evaluacion.metricas`.
   Salen `resultados/evaluacion/metricas_por_tema.csv`, `metricas_promedio.csv`, `metricas.png`,
   `clasificador.csv` y `conteos.csv` (llena a mano `total_web` buscando la misma consulta en openalex.org,
   como hizo Polaris).

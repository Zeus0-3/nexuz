# Reglas comunes para todos los agentes de contenido (léelas antes de escribir)

Raíz del repo: `C:\Users\Zeusl\Documents\Proyectos\Proyecto_Final_Antonio_del_Rio\NexuZ`. Lee también
`GUIA_PARA_CLAUDE.md`. El código de la app está **congelado** en la etiqueta git `v1.0-codigo`: NO lo modifiques
(`v3/`, `pasos/`, `web/`, `evaluacion/`). Si encuentras un error en él, repórtalo en tu respuesta final, no lo arregles.

## Qué es NexuZ (para que todos cuenten la misma historia)
- Nace de una necesidad real de Zeus: sus revisiones bibliográficas (cubículo de Alberto, base de conocimiento,
  museo virtual) se hacían cada vez más largas. Lo juntó con lo visto en el curso de IA (TF-IDF, K-means,
  aprendizaje supervisado, LLM local) y con sus proyectos personales de aprendizaje y automatización.
- Frase central: **«NexuZ filtra y acerca, no juzga.»** Nunca digas que NexuZ evalúa la calidad de un artículo.
- Flujo: pregunta → búsqueda en OpenAlex (~100 docs) → limpieza + TF-IDF → K-means (k por silhouette) + mapa 2D →
  una sola llamada al LLM local (Ollama) para la pregunta de enfoque, con respaldo sin LLM → tarjetas en 3 rondas
  (ronda 1 a ciegas para evaluar; rondas 2–3 con Rocchio) → grafo de conceptos + lista de lectura MMR → exportar
  .md/.bib/.ris.
- Trabajo relacionado clave: Polaris (Prado, Vanos y Rosales Chavez, 2026): **recupera** de varias bases y exporta RIS;
  su resumen no describe filtrado ni priorización (di «según su resumen», nunca «no filtra»). NexuZ ataca el paso siguiente.
- Evaluación: 5 temas reales calificados a ciegas por un experto cada uno (geotermia EAHE, eólica en México,
  disconfort térmico en oficinas, LLM para revisiones sistemáticas, secado solar de pigmentos). P@10 y nDCG@10 de tres
  sistemas (palabras clave, orden de OpenAlex, NexuZ). **Los resultados aún no existen**: nunca escribas números de
  resultados; usa el marcador `[RESULTADOS PENDIENTES]` o el archivo generado por script.

## Estilo
- Español de México, tuteo, frases cortas, tono cálido de acompañamiento («vamos a…», «fíjate que…»).
- Público del curso y los videos: **alguien que nunca ha programado**. Explica cada término la primera vez.
- Ortografía impecable con acentos. Términos técnicos y nombres de código en su forma original.
- Marcas de origen cuando afirmes un dato: [doc] documentación oficial, [probado] lo corriste tú, [supuesto].
- Citas solo con claves de `_compartido/referencias.bib` (formato Quarto `[@salton1988]`). Si necesitas una nueva,
  verifícala por DOI en OpenAlex (`https://api.openalex.org/works/doi:<doi>`) y agrégala con nota `[verificado-openalex]`.
  Prohibido inventar referencias, DOIs, cifras o salidas de código.

## Correr código (para salidas reales)
- Python del proyecto: `.venv\Scripts\python.exe` (desde la raíz, con `-m` para módulos: `-m v3.pruebas_aprender`).
- Pon `PYTHONIOENCODING=utf-8`. Hay caché de OpenAlex para estas consultas (no gastes saldo con otras):
  las 5 de `evaluacion/temas.json`. Usa sobre todo la de geotermia:
  `"earth-to-air heat exchanger" OR "earth-air heat exchanger"`.
- Scripts de prueba o demostración que escribas: guárdalos en `produccion/tutorial/epNN/` (nunca en el scratchpad).

## Archivos y formato
- Quarto: código en bloques ```` ```python ```` (no ejecutables); usa `code-annotations` con `# <1>` cuando expliques línea por línea.
- Cada carpeta de `produccion/` lleva un `COMO_FUNCIONA.md` corto: qué hay, cómo se corre, qué se configura y dónde.
- Fin de línea LF, UTF-8. No uses git (el director hace los commits).
- Licencia al pie de libros/presentación: código GPL-3.0, contenidos CC BY-SA 4.0, © 2026 Zeus Neory López Flores.

## Esquema de `produccion/tutorial/epNN/explicaciones.json` (lo lee el motor de video y el libro)
```json
{
  "episodio": "05",
  "titulo": "Limpiar texto y TF-IDF",
  "archivo": "pasos/paso2_limpiar.py",
  "intro_tecnologia": "scikit-learn es una biblioteca de Python que…",
  "bloques": [
    {"titulo": "Importar las herramientas", "desde": 1, "hasta": 8,
     "pasos": [{"linea": 3, "codigo": "import re", "que_hace": "…", "para_que": "…", "resultado": "…"}]}
  ],
  "salida": "salida.txt"
}
```
`linea` = número real de línea en el archivo de la versión congelada; `codigo` = texto exacto de esa línea.

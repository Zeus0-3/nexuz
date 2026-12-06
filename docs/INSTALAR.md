# Instalar NexuZ en Windows

1. **Python 3.12 o más nuevo** desde python.org. Marca "Add python.exe to PATH". NexuZ se probó con 3.14. [probado]
2. **Descarga o clona** la carpeta `NexuZ` y abre una terminal dentro de ella.
3. **Crea el entorno e instala las bibliotecas:**
   ```
   python -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   ```
4. **Stopwords de NLTK**: `pasos/paso2_limpiar.py` las usa desde `datos/nltk_data/`. Si faltan, descárgalas una vez con `nltk.download("stopwords", download_dir="datos/nltk_data")`. [supuesto: revisa la ruta en ese archivo si falla]
5. **Abre NexuZ:** doble clic en `NexuZ.bat`. El navegador se abre en `http://127.0.0.1:8000`.

## Opcional: clave de OpenAlex
Sin clave, NexuZ funciona igual, pero comparte un saldo diario pequeño. Para tener el tuyo:
1. Saca una clave gratuita en https://openalex.org/settings/api.
2. Copia `.env.example` como `.env` y escribe `OPENALEX_API_KEY=tu_clave`.
3. **Nunca subas `.env`.** Ya está en `.gitignore`.

Si se acaba el saldo, OpenAlex responde 429 y NexuZ muestra un aviso grande. Las búsquedas que ya hiciste salen de la caché.

## Opcional: LLM local con Ollama
1. Instala Ollama desde https://ollama.com.
2. Descarga un modelo, por ejemplo `ollama pull qwen3.5:9b` (varios GB).
3. Si Ollama no está prendido, NexuZ usa el respaldo sin LLM y no se rompe.

## Opcional: fuentes de pago
Están apagadas por defecto. Se activan con tu clave propia en `.env`. Lee [FUENTES_DE_PAGO.md](FUENTES_DE_PAGO.md) antes de activarlas.

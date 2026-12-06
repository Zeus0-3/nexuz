# Publicar NexuZ en GitHub (sin publicar todavía)

Es una guía paso a paso. Nada de esto se ha ejecutado aún.

## 1. Revisar qué se sube
`.gitignore` excluye `.venv/`, `.env`, `datos/cache/`, `datos/sesiones/`, `datos/etiquetas/`, `datos/nltk_data/`, `datos/modelo.joblib`, `resultados/` y `respaldo_v1/`.

## 2. Crear el repositorio local
```
cd NexuZ
git init
git add .
git status
```
Revisa la lista: no debe aparecer `.env` ni nada de `datos/`.

## 3. Buscar claves antes del primer commit
```
git grep -n -i -e api_key -e apikey -e token -e secret
```
Solo deben salir los nombres de variables (por ejemplo en `.env.example` o en `os.getenv(...)`). No deben salir valores. Si sale una clave real, quítala del archivo y cámbiala en el sitio de origen.
```
git commit -m "NexuZ v3"
```

## 4. Crear el repo en github.com
1. github.com → **New repository** → nombre `NexuZ`, **sin** README ni licencia (ya existen aquí).
2. Conecta y sube:
   ```
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/NexuZ.git
   git push -u origin main
   ```

## 5. Licencia
- Código: **MIT** (archivo `LICENSE`, autor Lopez Flores Zeus Neory, 2026). Es una propuesta: Zeus decide.
- Datos: los metadatos de OpenAlex son **CC0** [doc]. Cítalo de todos modos.
- No subas datos de fuentes de pago: sus términos limitan guardarlos o redistribuirlos (ver `FUENTES_DE_PAGO.md`).

## 6. GitHub Pages: solo la guía o la presentación
La app **no** corre en GitHub Pages porque necesita Python local (servidor, TF-IDF, K-means y Ollama). Pages solo sirve HTML estático.
- **Opción A, carpeta `docs/`:** copia `guia.html` y `nexuz.html` (con su carpeta `*_files/`, si la tienen) a `docs/`, y nombra la portada `index.html`. En Settings → Pages elige "Deploy from a branch", `main` y `/docs`.
- **Opción B, rama `gh-pages`:** `git checkout --orphan gh-pages`, deja solo los HTML y haz push de esa rama. En Pages elige `gh-pages` y `/ (root)`.
- Con Quarto, `quarto publish gh-pages nexuz.qmd` hace la opción B en un solo paso. [doc]

## 7. Opción: demo estática
Para enseñar NexuZ sin Python, exporta una sesión real (`datos/sesiones/<id>.json` y su `.md`) y publica una página de solo lectura con ese resultado. Hay que decir claramente que es una sesión guardada y no una búsqueda en vivo. [supuesto: esa página todavía no existe]

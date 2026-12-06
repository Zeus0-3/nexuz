# Fuentes de pago en NexuZ

Están **apagadas por defecto**. Cada conector se enciende solo si pones **tu propia clave** en `.env`. El proyecto no trae claves y ninguno de estos conectores se ha probado en vivo, así que todo el código queda como [supuesto] hasta que alguien con acceso lo pruebe.

Marca de acceso en la interfaz: **verde** = acceso abierto, **morado** = de pago/premium (`etiqueta: "pago"`). Si el proveedor no dice que es abierto, va morado.

| Proveedor | Módulo | Variable `.env` | Quién puede usarlo | Restricciones aplicadas en el código | Términos |
|---|---|---|---|---|---|
| ScienceDirect (Elsevier) | `v3/fuentes/pago/sciencedirect.py` | `ELSEVIER_API_KEY` (+ `ELSEVIER_INSTTOKEN`) | Institución suscrita; Elsevier verifica la clave antes de dar datos [doc] | PUT, `qs` ≤ 250 caracteres; caché permitida [doc] | https://dev.elsevier.com/policy.html · https://dev.elsevier.com/api_service_agreement.html (no leído completo) |
| Springer Nature (Meta v2) | `v3/fuentes/pago/springer.py` | `SPRINGER_API_KEY` | Uso personal, no comercial [doc] | No se guarda en caché (`guardar=False`); resúmenes con copyright [doc] | https://datasolutions.springernature.com/terms-conditions/ |
| IEEE Xplore | `v3/fuentes/pago/ieee.py` | `IEEE_API_KEY` | Clientes IEEE, uso educativo no comercial [doc] | Sin caché y sin TF-IDF/K-means/LLM (`para_ia=False`) por la cláusula de IA [doc]; enlace a Xplore | https://developer.ieee.org/API_Terms_of_Use2 |
| Web of Science Starter | `v3/fuentes/pago/wos.py` | `WOS_API_KEY` | Trial para cualquiera (50/día); institucional con suscripción [doc] | Solo metadatos (no trae resumen ni OA) [doc]; sin caché | https://clarivate.com/download/web-of-science-apis/ (no leído) |

**No integrado:** Scopus. Sus términos prohíben mostrar resúmenes en búsqueda federada y limitan el guardado [doc]; queda como enlace externo.

## Cómo activar

1. Copia `.env.example` como `.env` (si no lo tienes).
2. Quita el `#` de la variable del proveedor y pega tu clave.
3. Comprueba qué quedó activo:
   ```
   .venv/Scripts/python -c "import sys; sys.path.insert(0,'v3'); from fuentes import pago; print(pago.activas())"
   ```
4. Uso desde código: `registros, avisos = pago.buscar("consulta")`. Si una fuente falla, sale en `avisos` y las demás siguen.

## Pendiente antes de usar en serio
- Confirmar nombres de campos con una respuesta real (Springer `openAccess`, IEEE `access_type`/`content_type`) [supuesto].
- Leer completos el API Service Agreement de Elsevier y los Product/Service Terms de Clarivate.
- Respetar los límites: Elsevier 20 000/semana, Springer Basic 500/día [supuesto], WoS Trial 50/día. Una búsqueda por sesión.

## Fuentes gratuitas agregadas el 24 nov 2026 (contrastadas con ChatGPT y con las páginas oficiales)

| Fuente | Módulo | Qué hace | Regla que cumple |
|---|---|---|---|
| Semantic Scholar | `v3/fuentes/semanticscholar.py` | Busca artículos con resumen; color según `isOpenAccess` | Sin correo; clave opcional `SEMANTIC_SCHOLAR_API_KEY`. Licencia no comercial y enlaces con `utm_source=api` [doc: https://api.semanticscholar.org/license/] |
| Unpaywall | `v3/fuentes/unpaywall.py` | Corrige verde/morado por DOI (máximo 20 dudosos por sesión) | Solo si el usuario pone su correo en `UNPAYWALL_EMAIL`. Sin correo no hace nada [supuesto: sus términos no se pudieron leer, la página carga con JavaScript] |

**Descartadas o solo como enlace** (no cumplen las reglas o no se pudieron verificar):
- Lens.org: exige suscripción institucional. ChatGPT dijo que era gratis y es falso [doc: https://docs.api.lens.org/].
- Crossref: sin correo no aporta más que OpenAlex.
- Wiley, JSTOR, EBSCO y ProQuest: no se pudieron verificar sus términos.
- SAGE, ACS, RSC, IOP y ACM: sin API pública de búsqueda [supuesto, según ChatGPT].

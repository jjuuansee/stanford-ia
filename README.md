# Clases de IA de Stanford Online, separadas por tema

**👉 Página: https://jjuuansee.github.io/stanford-ia/**

Índice de los cursos y charlas de inteligencia artificial del canal de YouTube de Stanford Online
(CS229, CS224N, CS231N, CS336, CS234 y muchos más). Cada clase tiene un **separador por tema**:
la lista de capítulos con el minuto en que empieza cada uno. Haciendo clic en un capítulo, el video
arranca justo ahí.

> **Aviso:** es un índice **no oficial** hecho por estudiantes, sin relación con Stanford University
> ni con Stanford Online. Los videos son del canal de YouTube de Stanford Online y se ven con el
> reproductor de YouTube. Los resúmenes y capítulos se generaron automáticamente a partir de los
> subtítulos (con Claude) y pueden tener errores.

## Qué tiene

- **1187 videos** (≈1080 h) de 47 cursos y 11 colecciones de charlas, con **18 312 capítulos** con su minuto.
- Por cada clase: un resumen en español, los conceptos que se ven, los temas y el separador.
- Búsqueda por concepto ("transformers", "backpropagation", "RLHF"…) que lleva al minuto exacto.
- Exploración por tema (25 temas: optimización, transformers, RL, grafos, RAG, etc.).
- Tu avance (clases vistas, dónde quedaste, "Seguir viendo") se guarda **solo en tu navegador**.
- Atajos de teclado: `?` los muestra. `[` `]` cambian de capítulo y `/` abre la búsqueda.
- Algunos videos Stanford no deja verlos fuera de YouTube: en esos, los capítulos abren YouTube en ese minuto.

Si no querés usar la web, en [`markdown/`](markdown/README.md) hay lo mismo en Markdown: un archivo por clase,
un índice por curso y uno por tema.

## Cómo se armó

Todo el pipeline está en `scripts/`. Para correr la web en tu compu: `scripts/web.sh` (sirve `web/` en
http://localhost:8765).

| Paso | Script | Qué hace |
|---|---|---|
| 1 | `scripts/inventario.py` | Lista las playlists elegidas (`CURSOS`, `COLECCIONES`, `EXCLUIR`) y rescata videos sueltos de IA del canal → `data/inventario.json` |
| 2 | `scripts/subtitulos.py` | Baja los subtítulos en inglés (json3) con yt-dlp → `data/subs/`. Va despacio (10–20 s entre videos) |
| 2 (sin subtítulos) | `scripts/transcribir.py` | Para un video sin subtítulos: transcribe el audio con Whisper (faster-whisper `large-v3-turbo`, en CPU) |
| 3 | `scripts/segmentar_batch.py` | Arma el separador con la API de Anthropic (`claude-haiku-5-5`, Message Batches) → `data/segmentos/<id>.json` |
| 3 (alternativa) | `scripts/segmentar.py` | Lo mismo con `claude -p`, video por video |
| 4 | `scripts/generar.py` | Genera `markdown/` y `web/datos.js` |

- `data/subs/` (los subtítulos de YouTube, ~330 MB) **no está en el repo**. Para regenerar todo
  desde cero hay que volver a bajarlos con el paso 2. Los separadores ya hechos sí están, en `data/segmentos/`.
- Todo es retomable: si se corta, se vuelve a correr y sigue donde quedó.
- Para sumar un curso: agregar su playlist en `inventario.py` y correr los pasos 1 a 4.
- El paso 3 necesita `ANTHROPIC_API_KEY`. Costo medido: unos US$0,002 por video.
- `scripts/tanda.sh` hace una tanda chica de los pasos 2 a 4. Está pensada para correr cada hora con un timer,
  porque YouTube frena si se bajan muchos subtítulos seguidos.
- Si YouTube devuelve 429 en un video puntual: a veces toma como pista base de los subtítulos automáticos una
  detectada en otro idioma, y el `en` de yt-dlp es una traducción, que siempre da 429. La pista `en-orig`
  es el inglés real: `subtitulos.py --reintentar-429` la pide primero.

La web es un único `web/index.html` sin dependencias, más los datos en `web/datos.js`. Se publica en GitHub
Pages con `.github/workflows/pages.yml` cada vez que cambia algo en `web/`.

# Lecture 14: Data 2

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 14 de 17 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=9Cd0THLS1t0)

## Resumen

Segunda clase sobre datos para entrenar modelos de lenguaje. Se explican algoritmos de filtrado basados en modelos (n-gram con KenLM, fasttext e importance sampling) y sus aplicaciones (identificación de idioma, calidad, toxicidad), y luego algoritmos de deduplicación exacta (hashing, Bloom filters) y aproximada (MinHash y LSH).

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** filtrado basado en modelos, KenLM / Kneser-Ney, fasttext, importance sampling, hashing de n-grams, language identification, quality filtering, deduplicación exacta, Bloom filter, Jaccard similarity, MinHash, locality sensitive hashing (LSH)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9Cd0THLS1t0) | **Introducción y plan de la clase** | Repaso de la clase anterior y planteo de profundizar en filtrado de calidad y deduplicación como algoritmos de big data. |
| [01:07](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=67s) | **Primitiva general de filtrado** | Dado un target data chico y raw data enorme, se busca un subconjunto parecido al target con un método que generalice y sea muy rápido. |
| [02:44](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=164s) | **Filtrado con n-gram models y KenLM** | Se explica el conteo de n-grams, el smoothing de Kneser-Ney y cómo se usa la perplexity para filtrar, como hizo CCNet. |
| [08:34](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=514s) | **Clasificadores lineales con fasttext** | Fasttext reduce dimensionalidad con un clasificador casi lineal, usa n-grams con hashing y es mucho más barato que modelos grandes. |
| [13:24](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=804s) | **Importance sampling para selección de datos** | Se repasa importance resampling y se lo aplica estimando distribuciones sobre n-grams hasheados del target y del raw data. |
| [19:23](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=1163s) | **Receta común y preguntas** | Se unifican los tres métodos como scoring functions sobre el raw data y se discute la limitación de los n-grams locales. |
| [23:36](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=1416s) | **Identificación de idioma** | Se discute por qué filtrar por idioma, se prueba el modelo de fasttext y se muestra el caso de OpenWebMath. |
| [30:09](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=1809s) | **Filtrado de calidad** | Se revisan los clasificadores de calidad de GPT-3, Llama y phi-1, donde GPT-4 genera el target data. |
| [35:26](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=2126s) | **Filtrado de toxicidad** | Dolma entrena clasificadores fasttext con el dataset Jigsaw para detectar hate y NSFW. |
| [37:04](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=2224s) | **Duplicados exactos y casi duplicados** | Se muestran ejemplos de duplicación en la web, por qué la deduplicación ayuda y el espacio de diseño del problema. |
| [42:28](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=2548s) | **Hash functions y deduplicación exacta** | Se usan funciones de hash para agrupar ítems idénticos y quedarse con uno, como en C4. |
| [46:42](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=2802s) | **Bloom filters** | Se construye un Bloom filter, se analiza su tasa de falsos positivos y cómo elegir bins y cantidad de hash functions. |
| [58:34](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=3514s) | **Similitud de Jaccard y MinHash** | Se define near-duplicate vía Jaccard y se muestra que la probabilidad de colisión de MinHash es igual a la Jaccard. |
| [1:05:26](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=3926s) | **Locality sensitive hashing con bandas** | Se agrupan hash functions en bandas con estructura and/or para lograr un umbral de colisión nítido, ajustando b y r. |
| [1:13:32](https://www.youtube.com/watch?v=9Cd0THLS1t0&t=4412s) | **Preguntas y cierre** | Se discute deduplicación semántica, datos duplicados de alta calidad y se resumen las herramientas de filtrado y hashing. |

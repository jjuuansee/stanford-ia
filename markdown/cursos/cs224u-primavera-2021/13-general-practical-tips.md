# General Practical Tips

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 13 de 63 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=qt-TU_f0HDw)

## Resumen

Christopher Potts presenta pautas prácticas para proyectos de análisis de sentimiento supervisado: qué recursos (datasets y léxicos) considerar y cómo preprocesar los datos. Se centra en la tokenización (whitespace, Treebank y un tokenizador sensible al sentimiento), en los riesgos del stemming y en técnicas como el etiquetado morfosintáctico y el marcado de negación, mostrando con experimentos en OpenTable e IMDB el impacto de cada decisión.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Análisis de sentimiento supervisado, Tokenización por espacios (whitespace), Tokenizador Treebank, Tokenizador sensible al sentimiento, Stemming (Porter, Lancaster, WordNet), Etiquetado morfosintáctico (POS tagging), Marcado de negación con sufijo _NEG, Léxicos de sentimiento, Transferencia entre dominios, Clasificador Softmax, Entidades HTML y markup, Alargamiento emotivo (YAAAAY)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qt-TU_f0HDw) | **Recursos: datasets y léxicos de sentimiento** | Se presentan benchmarks como SST y DynaSent, y léxicos de sentimiento que pueden enriquecer el featurizado o los datos de entrenamiento. |
| [01:08](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=68s) | **Limpieza inicial y tokenización por espacios** | Se muestra un tweet de ejemplo y se analizan los problemas de dividir por espacios: menciones con dos puntos, fechas partidas, hashtags y links. |
| [02:41](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=161s) | **Tokenización Treebank y sus problemas** | Se explica cómo Treebank divide en muchos tokens y destruye menciones, hashtags, emoticones y links, lo que resulta problemático en redes sociales. |
| [03:43](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=223s) | **Tokenizador sensible al sentimiento** | Se describen los criterios para un tokenizador adaptado al dominio: preservar emoticones, menciones, mayúsculas, expresiones multipalabra y regularizar el alargamiento emotivo. |
| [05:46](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=346s) | **Experimentos de tokenización en OpenTable e IMDB** | Con un clasificador Softmax, el tokenizador sensible al sentimiento gana sobre Treebank y whitespace, sobre todo con pocos datos, y también en transferencia entre dominios. |
| [07:19](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=439s) | **Peligros del stemming: Porter, Lancaster y WordNet** | Porter y Lancaster colapsan distinciones de sentimiento (defense/defensive, complement/complicate), mientras WordNet es más conservador pero costoso; los experimentos muestran que el tokenizador sin stemming rinde mejor. |
| [10:26](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=626s) | **Etiquetado morfosintáctico y sus límites** | El POS tagging ayuda a distinguir sentidos según la categoría gramatical (arrest, fine), pero no alcanza para palabras ambiguas dentro de la misma categoría (mean, smart). |
| [11:59](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=719s) | **Marcado de negación con sufijo _NEG** | Se explica el método heurístico (Das y Chen, Pang et al.) que agrega _NEG a las palabras entre una negación y un signo de puntuación, para capturar el alcance de la negación. |
| [14:01](https://www.youtube.com/watch?v=qt-TU_f0HDw&t=841s) | **Resultados del marcado de negación en distintos dominios** | Se muestra que sentiment-aware tokenizer más marcado de negación supera consistentemente a los demás modelos en OpenTable y también en la prueba cruzada con IMDB. |

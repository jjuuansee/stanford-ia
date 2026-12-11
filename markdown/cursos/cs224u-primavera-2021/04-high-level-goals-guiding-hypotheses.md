# High-level Goals & Guiding Hypotheses

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 4 de 63 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=RiQgRJKqEhE)

## Resumen

La clase introduce la primera unidad del curso sobre representaciones distribuidas de palabras (vectores o embeddings) a partir de matrices de co-ocurrencia. Presenta un experimento mental de clasificación de sentimiento para mostrar que los patrones de co-ocurrencia contienen información sobre significado. Luego repasa las hipótesis distribucionales, las muchas decisiones de diseño que implica construir estos espacios y cómo GloVe y word2vec simplifican parte de ese proceso.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Embeddings de palabras, Matriz de co-ocurrencia palabra por palabra, Hipótesis distribucional, Espacios vectoriales de palabras, Reponderación de la matriz (PPMI, etc.), Reducción de dimensionalidad, Medidas de similitud (coseno, Euclidiana, Jaccard), GloVe, word2vec, Embeddings contextuales, Clasificación de sentimiento con lexicón, Baselines basados en conteos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RiQgRJKqEhE) | **Bienvenida y alcance de la primera unidad** | Se presenta la unidad sobre representaciones vectoriales de palabras y se anticipa el alcance de la clase y las hipótesis que guiarán el trimestre. |
| [00:34](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=34s) | **Matriz de co-ocurrencia palabra por palabra** | Se muestra la matriz de co-ocurrencias como punto de partida y se explica que en esos patrones puede haber información latente sobre significado. |
| [01:05](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=65s) | **Experimento mental con lexicón de sentimiento** | Se compara un escenario sin información útil con otro donde las co-ocurrencias con excellent y terrible permiten clasificar palabras nuevas con una regla simple. |
| [02:38](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=158s) | **Objetivos de alto nivel de la unidad** | Se plantea que los vectores deben codificar significados de unidades lingüísticas, concepto base para los modelos de deep learning posteriores. |
| [03:43](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=223s) | **Hipótesis distribucionales: Firth, Harris y Wittgenstein** | Se citan a Firth, Harris y Wittgenstein para justificar que el uso y la distribución de las palabras revelan su significado, y se incluye la formulación de Turney y Pantel sobre vectores similares. |
| [05:15](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=315s) | **Decisiones de diseño de la matriz y del contexto** | Se analizan las elecciones de diseño como el tipo de matriz (palabra por documento, por ventana, adjetivo por sustantivo), la tokenización y la definición de co-ocurrencia. |
| [06:17](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=377s) | **Reponderación, reducción y medidas de similitud** | Se explica que hay que reponderar la matriz, aplicar reducción de dimensionalidad y elegir una métrica de comparación como coseno o Euclidiana, porque cada decisión cambia qué se considera similar. |
| [07:19](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=439s) | **GloVe, word2vec y embeddings contextuales** | Se describe cómo GloVe y word2vec empaquetan el diseño, la reponderación y la reducción, y cómo los modelos contextuales unifican aún más esas decisiones. |
| [08:23](https://www.youtube.com/watch?v=RiQgRJKqEhE&t=503s) | **Baselines simples y la necesidad de experimentar** | Se señala que los baselines construidos con conteos son competitivos con modelos avanzados y que la combinación adecuada debe descubrirse empíricamente. |

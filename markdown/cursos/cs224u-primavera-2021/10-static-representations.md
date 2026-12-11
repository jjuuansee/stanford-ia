# Static Representations

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 10 de 63 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=K7wM6FUV0ds)

## Resumen

La clase explica cómo obtener representaciones estáticas de palabras a partir de modelos contextuales como BERT, un problema que surge porque estos modelos producen vectores que cambian según el contexto. Presenta dos métodos de Bommasani et al., el decontextualizado y el agregado, y resume los resultados en SimVerb-3500, donde las capas inferiores y el mean pooling dan los mejores resultados.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Representaciones estáticas vs. contextuales, BERT como caja negra, Capas y tokens especiales ([CLS], [SEP]), Embeddings posicionales, Tokenización en subpalabras (subword), Hugging Face: tokenizer y hidden_states, Enfoque decontextualizado, Enfoque agregado (context pooling), Mean pooling, Capas inferiores vs. superiores, SimVerb-3500 y correlación de Spearman

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=K7wM6FUV0ds) | **Motivación: embeddings estáticos desde BERT** | Se plantea la tensión entre los embeddings estáticos del curso y las representaciones contextuales de BERT, y la pregunta de si se pueden derivar los primeros a partir de los segundos. |
| [01:04](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=64s) | **Respuesta de Bommasani et al. y objetivos de la clase** | Se presenta el trabajo de Bommasani et al. como respuesta afirmativa y se propone tratar a BERT como caja negra que recibe secuencias y devuelve representaciones. |
| [02:05](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=125s) | **Estructura de BERT: capas y tokens especiales** | Se describe cómo BERT procesa secuencias con tokens [CLS] y [SEP], una capa de embedding y varias capas que producen una grilla de vectores. |
| [03:10](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=190s) | **Por qué BERT es contextual y posiciones** | Se muestra que el mismo token recibe representaciones distintas según su contexto y posición, incluso en la capa de embedding, que combina embedding estático y codificación posicional. |
| [04:43](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=283s) | **Tokenización por subpalabras y vocabulario de BERT** | Se explica cómo BERT divide palabras desconocidas en subpalabras, lo que le permite un vocabulario de unos 30.000 tokens frente a los 400.000 de GloVe. |
| [05:47](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=347s) | **Uso de tokenizer, modelo y hidden states** | Con Hugging Face se cargan el tokenizer y el modelo BERT con los mismos pesos preentrenados, y se obtienen los estados ocultos de las 13 capas con sus dimensiones. |
| [07:20](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=440s) | **Enfoque decontextualizado con pooling de subpalabras** | Se procesa cada palabra de forma aislada, se combinan sus subpalabras con un pooling (mean, max, min o last) y se elige la capa, obteniendo un vector estático aunque la entrada sea poco natural para BERT. |
| [08:52](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=532s) | **Enfoque agregado sobre contextos del corpus** | Se procesan muchos ejemplos del corpus que contienen la palabra objetivo y se promedian sus representaciones, lo que da entradas más naturales pero es muy costoso computacionalmente. |
| [10:25](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=625s) | **Resultados en SimVerb-3500: capas y pooling** | Se analizan los resultados con correlación de Spearman sobre SimVerb-3500, mostrando que las capas inferiores conservan mejor la información a nivel palabra y que mean es la mejor opción de pooling. |
| [11:30](https://www.youtube.com/watch?v=K7wM6FUV0ds&t=690s) | **Conclusiones: agregado vs. decontextualizado** | Se concluye que el enfoque agregado supera al decontextualizado, pero que este con mean pooling es competitivo y mucho más barato, mientras que min y max dan peores resultados. |

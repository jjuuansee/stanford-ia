# Modeling Strategies

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 36 de 63 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=T-ryhSTeXpM)

## Resumen

Chris Potts presenta estrategias de modelado para Natural Language Inference (NLI), desde features hand-built como word overlap y cross-product hasta modelos de deep learning. Compara los sentence encoding models, que codifican premisa e hipótesis por separado, con los modelos encadenados, que las procesan como una sola secuencia. Cierra con variantes como bidirectional, pooling y capas profundas, y adelanta que attention se verá en la próxima clase.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Natural Language Inference (NLI), Word overlap, Word cross-product features, Alineación premisa-hipótesis, Distributed representations, Sentence encoding models, RNN de dos parámetros separados, TreeNN, Chain models, Boundary marker, Pooling y bidirectional, Transfer desde NLI

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=T-ryhSTeXpM) | **Introducción y features hand-built básicas** | Se presenta la clase como complemento del notebook y se introduce word overlap como baseline de features para NLI. |
| [00:34](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=34s) | **Features de alineación, negación y WordNet** | Se explican word cross-product, relaciones de WordNet, edit distance, word differences, negación, cuantificadores y named entity recognition. |
| [02:40](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=160s) | **Paso a deep learning y sentence encoding con embeddings** | Se justifica el uso de arquitecturas profundas y se muestra cómo codificar premisa e hipótesis por separado promediando embeddings como GloVe. |
| [04:43](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=283s) | **Motivación del sentence encoding y transfer** | Se explica por qué codificar por separado ayuda a encontrar relaciones abstractas y puede servir para tareas más generales de pretraining. |
| [05:46](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=346s) | **Sentence encoding con RNN separadas** | Cada oración pasa por su propia RNN con parámetros distintos y los estados finales se combinan antes del clasificador. |
| [07:22](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=442s) | **Implementación en PyTorch del modelo de dos RNN** | Se describen los tres cambios necesarios en el código del notebook: dataset con pares, modelo con dos RNN y método predict. |
| [08:55](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=535s) | **TreeNN para sentence encoding** | Se presenta la variante con redes recursivas sobre árboles de parseo, útil en la literatura temprana aunque difícil de implementar eficientemente. |
| [09:57](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=597s) | **Modelos encadenados y uso del boundary marker** | Se propone concatenar premisa e hipótesis en una sola secuencia para una RNN estándar, separándolas con un marcador de frontera. |
| [11:32](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=692s) | **Híbrido: RNN separadas encadenadas por estado** | El estado oculto final de la premisa inicializa la RNN de la hipótesis, combinando parámetros separados con un flujo continuo. |
| [12:04](https://www.youtube.com/watch?v=T-ryhSTeXpM&t=724s) | **Otras variantes: bidireccional, pooling y capas profundas** | Se mencionan bidirectional, pooling con max o mean sobre todos los estados, capas ocultas adicionales y el adelanto de attention para la próxima clase. |

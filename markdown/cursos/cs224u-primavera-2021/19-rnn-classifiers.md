# RNN Classifiers

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 19 de 63 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=7n9zQ169b8Q)

## Resumen

Christopher Potts presenta los RNN classifiers como el primer paso hacia el deep learning en análisis de sentimientos. Explica la estructura del modelo (embeddings, matrices de pesos recurrentes y clasificador softmax sobre el estado final), compara la idea con las representaciones distribuidas, menciona las limitaciones de las RNN simples frente a las LSTM y muestra cómo entrenarlas con el código del curso.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** RNN classifier, Estado oculto (hidden state), Matrices de pesos wxh y whh, Clasificador softmax sobre el estado final, Embeddings y GloVe, Representaciones distribuidas (suma o promedio), Backpropagation a través del tiempo, LSTM, Early stopping, Fine-tuning de modelos contextuales como BERT, vectorize=False, sst.experiment

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7n9zQ169b8Q) | **Introducción a los RNN classifiers en la serie** | Potts ubica el video como la última parte de la serie sobre análisis de sentimientos supervisado y presenta el modelo como el primer paso al deep learning. |
| [00:35](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=35s) | **Embeddings, pesos recurrentes y estado oculto** | Se describe cómo cada token se busca en el espacio de embeddings y cómo las matrices wxh y whh combinan la entrada con el estado oculto en cada paso temporal. |
| [01:38](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=98s) | **Clasificador softmax sobre el estado final** | El estado oculto final se usa como entrada de un clasificador softmax estándar, y se mencionan extensiones como la ejecución bidireccional. |
| [02:09](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=129s) | **Recursos de implementación y ruta de estudio** | Potts recomienda estudiar la implementación de referencia en NumPy incluida en el código del curso para entender el cómputo secuencial y la propagación del error. |
| [03:14](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=194s) | **Relación con representaciones distribuidas** | Se compara la suma o el promedio de embeddings con la RNN, que aprende una forma de combinación mucho más general y ajustada al problema. |
| [04:16](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=256s) | **Preparación de datos y entrada como listas de vectores** | Se explica que la entrada de la RNN es una lista de vectores obtenidos de un espacio de embeddings fijo, y que con modelos contextuales como BERT esos vectores podrían obtenerse directamente de los tokens. |
| [05:49](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=349s) | **Limitaciones de las RNN simples y LSTM** | Las RNN vanilla rinden mal en secuencias largas porque la señal de error se pierde o distorsiona, y las celdas LSTM controlan el flujo de información para mitigar ese problema. |
| [06:51](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=411s) | **Código con sst: GloVe y configuración del modelo** | Se muestra cómo definir la función de features con secuencias de tokens en minúscula, cargar embeddings GloVe de 50 dimensiones y configurar el Torch RNN classifier. |
| [08:25](https://www.youtube.com/watch?v=7n9zQ169b8Q&t=505s) | **Early stopping y experimentos con vectorize=False** | Se explica el uso de early stopping para optimizar el entrenamiento y que, en deep learning, hay que desactivar vectorize porque el modelo procesa las secuencias directamente en lugar de usar un DictVectorizer. |

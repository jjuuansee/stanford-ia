# Lecture 7: Recurrent Neural Networks

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 7 de 18 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=kG2lAPBF7zA)

## Resumen

Clase de CS231N sobre modelado de secuencias con Recurrent Neural Networks (RNNs). Arranca con aclaraciones de dropout y LayerNorm, explica cómo funciona un RNN vanilla con un ejemplo construido a mano, backpropagation through time, language models a nivel carácter y aplicaciones en visión. Cierra con el problema de vanishing/exploding gradients, las LSTMs y el regreso de ideas de RNN en modelos como Mamba y RWKV.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** RNN y hidden state, Recurrencia con pesos compartidos, Vanilla RNN con tanh, Backpropagation through time, Truncated backpropagation, Character-level language model, Embedding layer, Sampling vs greedy decoding, Vanishing/exploding gradients, LSTM y gates, State space models (Mamba, RWKV)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kG2lAPBF7zA) | **Aclaraciones sobre dropout y LayerNorm** | Se corrige la confusión sobre cómo escalar las probabilidades de dropout en test time y se muestra con un experimento que LayerNorm ayuda con malas inicializaciones pero no las reemplaza. |
| [02:38](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=158s) | **Repaso de entrenamiento y Weights & Biases** | Recap de lo visto sobre redes no recurrentes (inicialización, transfer learning, babysitting del entrenamiento) y presentación de Weights & Biases para comparar hyperparameters. |
| [04:45](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=285s) | **Tipos de tareas de modelado de secuencias** | Se presentan los esquemas one to many, many to one y many to many con ejemplos como image captioning y clasificación de video. |
| [07:18](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=438s) | **Qué es un RNN y su recurrencia** | Se define el hidden state, el RNN desenrollado, la fórmula de recurrencia con pesos compartidos y la función que convierte el hidden state en output. |
| [13:06](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=786s) | **Vanilla RNN y ejemplo construido a mano** | Con tanh como activación, se arma a mano un RNN con ReLU que detecta unos repetidos, mostrando qué hacen cada una de las matrices de pesos. |
| [24:11](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=1451s) | **Gradientes y backpropagation through time** | Se explica cómo calcular los gradientes en los casos many to many, many to one y one to many, sumando los gradientes de los pesos compartidos. |
| [27:24](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=1644s) | **Truncated backpropagation through time** | Para evitar quedarse sin memoria con secuencias largas, se procesa en ventanas fijas arrastrando el hidden state pero cortando los gradientes entre bloques. |
| [36:19](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=2179s) | **Language model a nivel carácter** | Se plantea la predicción del siguiente carácter como clasificación con softmax, usando one hot encoding, embedding layer y sampling de a un carácter. |
| [39:29](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=2369s) | **Resultados, tokens y estrategias de sampling** | Se muestran ejemplos con Shakespeare y código de Linux, se conecta con los LLMs actuales y se discute greedy decoding versus sampling y beam search. |
| [45:48](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=2748s) | **Interpretando las activaciones del RNN** | Se visualizan celdas individuales que rastrean comillas, largo de línea, sentencias if y profundidad de código. |
| [48:22](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=2902s) | **Ventajas y desventajas de los RNNs** | Se comparan el contexto ilimitado y el tamaño fijo del modelo contra la lentitud secuencial en entrenamiento y la pérdida de información de largo plazo. |
| [50:58](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=3058s) | **RNNs en visión: captioning, VQA y navegación** | Se combina una CNN preentrenada con un RNN para image captioning y se muestran errores por sesgos del dataset, además de visual question answering, dialogue y navegación. |
| [56:40](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=3400s) | **RNNs multicapa** | Se explica cómo se apilan capas de RNN, con pesos compartidos en el tiempo dentro de cada capa y pesos distintos entre capas. |
| [58:22](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=3502s) | **Vanishing y exploding gradients** | Se analiza el gradiente entre hidden states, que involucra la derivada de tanh y la matriz Whh, y por qué lleva a gradientes que se desvanecen o explotan. |
| [1:04:45](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=3885s) | **LSTMs y conexión con ResNets** | Se presentan los gates de las LSTMs y su camino sin activaciones para preservar información, relacionándolo con las skip connections de ResNets. |
| [1:09:28](https://www.youtube.com/watch?v=kG2lAPBF7zA&t=4168s) | **Resurgimiento: Mamba, RWKV y cierre** | Se explica cómo los state space models logran modelado lineal con contexto largo frente al costo cuadrático de los transformers y se resumen las conclusiones de la clase. |

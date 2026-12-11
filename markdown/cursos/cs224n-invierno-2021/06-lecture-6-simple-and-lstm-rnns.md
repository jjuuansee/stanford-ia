# Lecture 6 - Simple and LSTM RNNs

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 6 de 23 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=0LixFSa7yts)

## Resumen

Clase 6 del CS224N sobre RNN. Se repasa el entrenamiento de language models con RNN (cross-entropy, teacher forcing, backpropagation through time), se analiza el problema de los gradientes que desaparecen o explotan y cómo lo resuelven las LSTM, y se cierra con las RNN bidireccionales y la preview de los transformers.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Recurrent Neural Networks (RNN), Language models, Cross-entropy loss, Teacher forcing, Backpropagation through time, Vanishing gradients, Exploding gradients y gradient clipping, LSTM, Cell state y compuertas (forget, input, output), Perplexity, Bidirectional RNN, Conditional language models

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0LixFSa7yts) | **Logística del curso y repaso de language models** | Se anuncian el tema del final project y los mentores, y se repasa qué es un language model y el primer modelo de RNN. |
| [02:11](https://www.youtube.com/watch?v=0LixFSa7yts&t=131s) | **Plan de la clase y recap de la RNN** | Se presenta el temario del día y se recuerda la RNN simple con su hidden state y la capa softmax de salida. |
| [04:50](https://www.youtube.com/watch?v=0LixFSa7yts&t=290s) | **Entrenamiento de RNN-LM con teacher forcing** | Se explica la loss de cross-entropy sobre el corpus, el teacher forcing y el entrenamiento por batches con SGD. |
| [11:16](https://www.youtube.com/watch?v=0LixFSa7yts&t=676s) | **Backpropagation through time y gradiente de Wh** | Se muestra cómo se suman los gradientes de la matriz de pesos compartida en cada paso y se introduce el truncated BPTT. |
| [18:06](https://www.youtube.com/watch?v=0LixFSa7yts&t=1086s) | **Generación de texto con RNN: ejemplos** | Se explica cómo generar texto muestreando palabra a palabra con tokens de inicio y fin, y se muestran ejemplos entrenados con Harry Potter y recetas. |
| [23:51](https://www.youtube.com/watch?v=0LixFSa7yts&t=1431s) | **Perplexity como métrica de evaluación** | Se define la perplexity como la exponencial de la cross-entropy, con su interpretación histórica y valores típicos de n-gram frente a RNN. |
| [29:49](https://www.youtube.com/watch?v=0LixFSa7yts&t=1789s) | **Usos de language models y RNN en tareas** | Se muestran aplicaciones de los language models y de las RNN en sequence tagging, clasificación de sentimiento, encoders, decoders y modelos condicionales. |
| [37:14](https://www.youtube.com/watch?v=0LixFSa7yts&t=2234s) | **Vanishing y exploding gradients en RNN** | Se explica con eigenvalores por qué los gradientes se desvanecen en dependencias largas, y cómo el gradient clipping controla los gradientes que explotan. |
| [48:22](https://www.youtube.com/watch?v=0LixFSa7yts&t=2902s) | **Origen histórico de LSTM** | Se cuenta el origen de las LSTM en los trabajos de Hochreiter, Schmidhuber y Gers, y la importancia del forget gate. |
| [52:03](https://www.youtube.com/watch?v=0LixFSa7yts&t=3123s) | **Ecuaciones de la LSTM: compuertas y cell state** | Se describen las tres compuertas, el cell state como memoria, la actualización aditiva y su versión gráfica. |
| [1:03:15](https://www.youtube.com/watch?v=0LixFSa7yts&t=3795s) | **Memoria efectiva y el nombre de LSTM** | Se compara la memoria de unos 7 pasos de la RNN simple con unos 100 de la LSTM y se explica de dónde viene el nombre. |
| [1:06:30](https://www.youtube.com/watch?v=0LixFSa7yts&t=3990s) | **Adopción de LSTM y declive frente a transformers** | Se repasa cómo las LSTM dominaron NLP entre 2013 y 2016 según la competencia WMT, y cómo luego fueron reemplazadas por transformers. |
| [1:09:07](https://www.youtube.com/watch?v=0LixFSa7yts&t=4147s) | **Gradientes en redes profundas: ResNet y Highway** | Se explica que el vanishing gradient afecta a cualquier red profunda y se presentan conexiones residuales, DenseNet y HighwayNets como soluciones. |
| [1:11:41](https://www.youtube.com/watch?v=0LixFSa7yts&t=4301s) | **Preguntas sobre LSTM y compuertas** | Se responden preguntas sobre cuándo usar una RNN simple, cómo aprenden las compuertas y por qué la suma del cell state ayuda a los gradientes. |
| [1:16:33](https://www.youtube.com/watch?v=0LixFSa7yts&t=4593s) | **RNN bidireccionales y contexto derecho** | Se explica cómo concatenar una RNN hacia adelante y otra hacia atrás para tener contexto izquierdo y derecho, y dónde no se puede usar. |
| [1:20:43](https://www.youtube.com/watch?v=0LixFSa7yts&t=4843s) | **Cierre y preview de transformers y BERT** | Se cierra la clase anunciando que el resto de las RNN queda para la próxima clase y se adelanta BERT como modelo bidireccional basado en transformers. |

# Lecture 9 - Self- Attention and Transformers

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 9 de 23 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=ptuGllU5SQQ)

## Resumen

La clase explica por qué la recurrencia de las RNN limita el procesamiento de secuencias (dependencias largas y falta de paralelismo) y cómo el self-attention puede reemplazarla como bloque básico. Luego desarrolla la arquitectura Transformer: queries, keys y values, codificación posicional, multi-head attention, residual connections, layer normalization y enmascarado en el decoder. Cierra con resultados en traducción y benchmarks, y con el costo cuadrático de la atención y algunas variantes eficientes.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** self-attention, queries, keys y values, paralelizabilidad, dependencias de largo alcance, codificación posicional, multi-head attention, residual connections, layer normalization, scaled dot product attention, enmascarado del futuro, cross-attention, costo cuadrático en T²

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ptuGllU5SQQ) | **Bienvenida y logística del curso** | Se presenta la clase 9 y se recuerdan entregas: assignment 4, encuesta de mitad de cuatrimestre y propuesta del proyecto final. |
| [02:13](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=133s) | **Contexto: encoder-decoder con LSTM y atención** | Se recuerda el esquema encoder-decoder con LSTM bidireccional, el cuello de botella del último vector y cómo la atención lo resolvió. |
| [04:23](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=263s) | **Problemas de las RNN: dependencias largas y paralelismo** | Se explica que las RNN codifican localidad lineal, que las dependencias lejanas cuestan por gradientes y que el cómputo secuencial impide paralelizar en el tiempo. |
| [09:48](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=588s) | **Ventanas de palabras como alternativa a la recurrencia** | Se presentan los modelos de word window (convoluciones 1D) que eliminan la dependencia temporal, aunque siguen con problemas para dependencias largas. |
| [13:32](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=812s) | **Self-attention: intuición, ecuaciones y diferencia con fully connected** | Se define self-attention con queries, keys y values, se muestran las ecuaciones con softmax sobre afinidades y se explica por qué sus pesos dinámicos difieren de una capa fully connected. |
| [22:25](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=1345s) | **Orden de palabras y codificación posicional** | Se muestra que self-attention es invariante al orden y se introducen las representaciones posicionales, sinusoidales y aprendidas, sumadas a los inputs. |
| [29:46](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=1786s) | **Feed-forward por palabra y enmascarado del futuro** | Se agrega una red feed-forward compartida para introducir no linealidad y se enmascara el futuro sumando negativo infinito a las afinidades en el decoder. |
| [36:41](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=2201s) | **Arquitectura del Transformer y componentes de atención** | Se presenta la estructura general encoder-decoder y cómo se generan keys, queries y values mediante matrices lineales aplicadas a la entrada, con implementación matricial. |
| [42:58](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=2578s) | **Multi-head attention** | Se explica usar múltiples cabezas con matrices Q, K y V de menor dimensión, concatenarlas y mezclarlas con una matriz aprendida, manteniendo un costo similar. |
| [46:37](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=2797s) | **Residual connections y layer normalization** | Se explican las conexiones residuales, que ayudan al flujo de gradientes y a la forma de la función de pérdida, y la normalización por capa con ganancia y sesgo opcionales. |
| [53:57](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=3237s) | **Scaled dot product y máscara en todas las capas** | Se justifica dividir las afinidades por la raíz de la dimensión para evitar softmax muy picudos y se aclara que el enmascarado debe aplicarse en todas las capas del decoder. |
| [58:08](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=3488s) | **Bloques del encoder y decoder con cross-attention** | Se arman los bloques completos del encoder y del decoder, con masked self-attention y cross-attention hacia los estados del encoder, cada uno con residual y layer norm. |
| [1:04:23](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=3863s) | **Resultados de Transformers en traducción y benchmarks** | Se muestran mejoras de BLEU en traducción, resultados en summarization frente a seq2seq con atención y la dominancia de Transformers en GLUE y SuperGLUE. |
| [1:07:37](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=4057s) | **Preguntas sobre el escalado por raíz de d** | Se discute en el aula por qué dividir por la raíz de la dimensión si luego hay layer norm, y se reconoce que la justificación exacta no está clara de memoria. |
| [1:10:44](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=4244s) | **Costo cuadrático de self-attention y variantes eficientes** | Se analiza el costo O(T²·d) de la atención para secuencias largas y se presentan alternativas como Linformer y mezclas de atención local, global y aleatoria. |
| [1:15:33](https://www.youtube.com/watch?v=ptuGllU5SQQ&t=4533s) | **Cierre: pretraining y cuándo usar RNN** | Se anuncia la clase de pretraining del jueves y se responde que las RNN solo conviene usarlas donde la recurrencia aporta algo concreto, como en reinforcement learning. |

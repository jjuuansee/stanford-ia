# Time Mixing: LSTMs, Attention & SSMs

**CS312 — Deep Learning Alchemy** · Clase 11 de 12 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=9lrkGaHZbJk)

## Resumen

Clase de Stanford CS312 sobre cómo propagar y mezclar información a lo largo del tiempo en modelos de secuencias. Recorre RNNs, LSTMs y GRUs, el surgimiento de attention (con el problema de los attention sinks), los state space models modernos como Mamba y Gated DeltaNet, y la capacidad de memoria de cada arquitectura. Cierra con los híbridos de attention y SSMs que se usan en la práctica.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** attention residuals, vanishing/exploding gradients, LSTM y forget gate, GRU, attention sinks, linear attention, state space models, Mamba-2, Gated DeltaNet, capacidad de memoria del estado, KV cache, modelos híbridos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9lrkGaHZbJk) | **Repaso: attention residuals en profundidad** | Se cierra la clase anterior con attention residuals, que reemplazan el skip connection identidad por un promedio ponderado de bloques previos, con sus riesgos de dead units y costos de memoria. |
| [04:17](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=257s) | **Profundidad vs. tiempo: diferencias clave** | Se plantea que propagar señal en el tiempo difiere de la profundidad por la dependencia de posición y el weight sharing, y se presentan los ejes de la clase: propagación, mezcla y capacidad. |
| [08:00](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=480s) | **Jacobianos con múltiples entradas y salidas** | Se generaliza el end-to-end Jacobian a muchas entradas y salidas para pensar en propagación punto a punto, mezcla y cuántas cosas puede recordar el modelo. |
| [12:14](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=734s) | **RNNs y gradientes que explotan o se desvanecen** | Se explica por qué las RNN simples son inestables de entrenar, con el rol de los Jacobianos repetidos, el gradient clipping y los pesos compartidos que empeoran el problema. |
| [17:28](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=1048s) | **LSTM: conexión residual en el tiempo y forget gate** | Se construye el LSTM como un residual stream temporal con input gate, y se muestra por qué hace falta el forget gate para controlar el crecimiento de la varianza con gates dependientes de los datos. |
| [25:25](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=1525s) | **GRU y búsquedas de arquitecturas recurrentes** | Se presenta el GRU como simplificación del LSTM, estudios que muestran que forget gate y output tanh son esenciales, y las limitaciones de contexto y paralelización de estas arquitecturas. |
| [32:20](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=1940s) | **Nacimiento de attention y conexiones directas** | Se explica que attention surge en traducción automática como atajo que conecta directamente entradas con salidas, evitando el procesamiento secuencial y aprovechando mejor el contexto. |
| [37:39](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=2259s) | **Mixing en attention y el problema del no-op** | Se analiza cómo softmax attention maneja retrieval y promedios pero no puede hacer un no-op, lo que lleva a que los modelos busquen soluciones alternativas. |
| [42:18](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=2538s) | **Attention sinks y massive activations** | Se muestran los sinks en BERT y LLMs actuales, las activaciones masivas en la posición 0 y su relación con la eviction del KV cache. |
| [46:28](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=2788s) | **Soluciones a los sinks y preguntas** | Se discuten fixes como sigmoid sin normalizar, logit extra, sink token explícito y gated attention, junto con preguntas sobre por qué importan. |
| [53:16](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=3196s) | **Linear attention y forma recurrente** | Se muestra cómo quitar el softmax permite reordenar paréntesis, pasando de costo cuadrático a una forma recurrente eficiente en inferencia. |
| [56:23](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=3383s) | **Mamba-2 y Gated DeltaNet** | Se presentan dos familias de SSMs modernos: Mamba-2 con forget gate y Gated DeltaNet que proyecta fuera lo viejo al escribir nuevas claves y valores. |
| [1:03:14](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=3794s) | **Estados matriciales y comparación de arquitecturas** | Se contrasta el estado vectorial de LSTM con el estado matricial de los SSMs y se resumen fortalezas y debilidades de attention, LSTM y SSMs en retrieval, promedio y no-op. |
| [1:08:32](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=4112s) | **Capacidad de memoria del estado** | Se discute cuánto puede almacenar cada arquitectura, con estudios sobre LSTM, análisis de señal vs. ruido en lecturas de matrices y el benchmark MQAR con su sensibilidad al learning rate. |
| [1:17:58](https://www.youtube.com/watch?v=9lrkGaHZbJk&t=4678s) | **Híbridos en la práctica y cierre** | Se muestra que los modelos reales combinan capas de SSM con pocas de attention, con ratios como 3 a 1 o hasta 12 a 1, y se recapitula la clase. |

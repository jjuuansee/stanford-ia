# Lecture 6 – Language Models and RNNs

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 6 de 22 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=iWea12EAu6U)

## Resumen

La clase presenta el language modeling como la tarea de predecir la siguiente palabra y recorre los modelos n-gram, sus límites de sparsity y almacenamiento, y las ventajas de los modelos neuronales de ventana fija. Luego introduce las redes neuronales recurrentes (RNN), cómo se entrenan con backpropagation through time, cómo se evalúan con perplexity y cómo se usan para generación de texto, tagging y clasificación.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Language modeling, n-gram language model, Sparsity problem, Smoothing, Backoff, Fixed-window neural language model, Recurrent neural network (RNN), Hidden state, Backpropagation through time, Cross-entropy loss, Perplexity, Conditional language model

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iWea12EAu6U) | **Introducción y mapa de la clase** | La TA presenta el temario del día: language modeling y RNN, que son ideas clave para el resto del curso. |
| [00:37](https://www.youtube.com/watch?v=iWea12EAu6U&t=37s) | **Language modeling: predecir la siguiente palabra** | Se define la tarea de predecir la próxima palabra a partir del contexto, con ejemplos cotidianos como el autocompletado. |
| [02:12](https://www.youtube.com/watch?v=iWea12EAu6U&t=132s) | **LM como distribución de probabilidad sobre textos** | Se explica que un language model asigna probabilidad condicional a la siguiente palabra y, por regla de la cadena, a un texto completo. |
| [03:43](https://www.youtube.com/watch?v=iWea12EAu6U&t=223s) | **N-gramas y estimación por conteos** | Se define qué es un n-gram, el supuesto de Markov de depender solo de las N-1 palabras previas y cómo estimar probabilidades contando en un corpus. |
| [07:54](https://www.youtube.com/watch?v=iWea12EAu6U&t=474s) | **Sparsity, smoothing y backoff en n-gramas** | Se muestran los problemas de conteos cero en el numerador y en el denominador, y las soluciones de smoothing y backoff. |
| [10:33](https://www.youtube.com/watch?v=iWea12EAu6U&t=633s) | **Límites de los n-gramas y generación de texto** | Se explica por qué aumentar N empeora el sparsity y el almacenamiento, y se muestra un ejemplo de generación incoherente con un trigram model. |
| [14:45](https://www.youtube.com/watch?v=iWea12EAu6U&t=885s) | **Fixed-window neural language model** | Se presenta un modelo neuronal de ventana fija con embeddings concatenados, capa oculta y softmax, y sus ventajas frente a los n-gramas. |
| [21:02](https://www.youtube.com/watch?v=iWea12EAu6U&t=1262s) | **RNN: estados ocultos y pesos compartidos** | Se introduce la RNN, que procesa secuencias de largo arbitrario con la misma matriz de pesos en cada paso y con un estado oculto que se actualiza. |
| [26:23](https://www.youtube.com/watch?v=iWea12EAu6U&t=1583s) | **Ventajas y desventajas de la RNN** | Se comparan ventajas como tamaño de modelo fijo y eficiencia de pesos con desventajas como cómputo secuencial lento y dificultad para recordar información lejana. |
| [33:15](https://www.youtube.com/watch?v=iWea12EAu6U&t=1995s) | **Entrenamiento con cross-entropy y SGD** | Se define la loss como cross-entropy promediada sobre los pasos de tiempo y se explica por qué se usan secuencias y batches con stochastic gradient descent. |
| [35:51](https://www.youtube.com/watch?v=iWea12EAu6U&t=2151s) | **Backpropagation through time** | Se deriva que el gradiente respecto de la matriz recurrente es la suma de sus contribuciones en cada paso, usando la regla de la cadena multivariable. |
| [41:38](https://www.youtube.com/watch?v=iWea12EAu6U&t=2498s) | **Generación de texto con RNN y ejemplos** | Se muestra el proceso de muestreo repetido y ejemplos de texto generado entrenado con discursos de Obama, Harry Potter, recetas y nombres de colores. |
| [51:40](https://www.youtube.com/watch?v=iWea12EAu6U&t=3100s) | **Perplejidad como métrica de evaluación** | Se define la perplexity como la inversa de la probabilidad del corpus normalizada, equivalente a la exponencial de la cross-entropy, y se muestra su mejora con RNN. |
| [54:19](https://www.youtube.com/watch?v=iWea12EAu6U&t=3259s) | **Para qué sirve el language modeling** | Se argumenta que el language modeling es un benchmark de comprensión del lenguaje y un componente de tareas como predictive typing, speech recognition, corrección y traducción automática. |
| [59:24](https://www.youtube.com/watch?v=iWea12EAu6U&t=3564s) | **RNN para tagging, clasificación y modelos condicionales** | Se muestran RNN usadas para part-of-speech tagging, sentiment classification con encoding de la oración, encoder en question answering y language models condicionales como speech recognition. |
| [1:07:11](https://www.youtube.com/watch?v=iWea12EAu6U&t=4031s) | **Terminología: vanilla RNN, GRU y LSTM** | Se aclara que vanilla RNN es la versión de la clase, que existen variantes como GRU y LSTM, y que se verán multi-layer RNN en la próxima clase. |

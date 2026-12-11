# Lecture 3

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 3 de 18 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=wO4Re8HoNtw)

## Resumen

La clase introduce la transferencia de conocimiento con fine-tuning y después plantea el problema del meta-learning: aprender a aprender a partir de muchas tareas para resolver tareas nuevas con muy pocos datos. Cierra con el enfoque black-box, que parametriza el procedimiento de aprendizaje con una red neuronal, y lo ilustra con few-shot classification en Omniglot.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Transfer learning, Fine-tuning, Multi-task learning, Meta-learning, Few-shot learning, k-shot y N-way, Support set y query set, Distribución de tareas (i.i.d.), Black-box meta-learning, Hiper-redes (hypernetworks), Domain shift, Omniglot

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wO4Re8HoNtw) | **Logística del curso y objetivos de la clase** | Se anuncian las fechas de homework 0 y 1, la guía de Azure para usar GPUs, el plan de la clase y los objetivos de entender multi-task, transfer y meta-learning. |
| [02:08](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=128s) | **Transfer learning frente a multi-task learning** | Se define transfer learning como resolver una tarea objetivo usando conocimiento de una tarea fuente, sin acceso directo a los datos fuente, y se compara con multi-task learning. |
| [04:09](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=249s) | **Cuándo conviene transfer learning** | Se discuten escenarios como pocos datos en la tarea objetivo, datasets fuente muy grandes o tareas fuente que ya no interesan, con preguntas de la audiencia. |
| [07:18](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=438s) | **Fine-tuning y prácticas para que funcione** | Se explica fine-tuning como inicializar con pesos preentrenados y seguir con gradient descent, junto con trucos como learning rates chicos, congelar capas y elegir arquitecturas residuales. |
| [11:00](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=660s) | **Fine-tuning con pocos datos de texto** | Se muestra un ejemplo de clasificación de texto con preentrenamiento de language model, donde el beneficio se mantiene aun con pocos ejemplos, y se responden preguntas sobre otras formas de transferir conocimiento. |
| [14:49](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=889s) | **Definición y dos visiones del meta-learning** | Se presenta el problema de meta-learning como aprender de un conjunto de tareas para resolver rápido una tarea nueva, con una visión mecanística y otra probabilística basada en priors y posteriors. |
| [17:31](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=1051s) | **Ejemplo few-shot: meta-entrenamiento y meta-test** | Con un ejemplo de clasificación de imágenes se muestra cómo armar mini train sets y test sets durante el meta-entrenamiento, y cómo se evalúa luego en tareas held-out. |
| [20:35](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=1235s) | **Distribución de tareas, i.i.d. y preguntas** | Se explica que las tareas se muestrean de una distribución compartida que debe tener estructura, con ejemplos como velocidades de un robot o parámetros de distribuciones, y se responden preguntas sobre domain shift, loss functions y orden de tareas. |
| [30:58](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=1858s) | **Terminología k-shot y N-way, y comparación de problemas** | Se definen task training set, support set, query set, k-shot y N-way, y se recapitulan las diferencias entre multi-task, transfer y meta-learning, incluyendo preguntas sobre zero-shot. |
| [40:26](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=2426s) | **Formulación del meta-learning como aprender un procedimiento** | Se plantea el aprendizaje como una función f que toma un dataset y un input de test para predecir su label, y se optimiza f sobre un conjunto de datasets con parámetros theta. |
| [43:35](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=2615s) | **Black-box: red neuronal que genera los parámetros** | Se describe cómo una red recurrente o de otro tipo toma el dataset de entrenamiento, produce una activación phi y otra red la usa para predecir, optimizando solo theta mediante una loss sobre el test set. |
| [48:54](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=2934s) | **Entrenamiento paso a paso del black-box** | Se describe el ciclo de muestrear tareas, partir support y query, calcular la loss y actualizar theta, y se aclara que phi es una activación y no un parámetro que se optimiza directamente. |
| [52:40](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=3160s) | **Arquitecturas para f: RNN frente a promedio de features** | Se comparan LSTMs, Neural Turing Machines y una red feedforward con promedio, que es invariante a permutaciones y paralelizable, además de mencionar attention y convoluciones temporales. |
| [59:54](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=3594s) | **Resultados black-box en Omniglot y mini-ImageNet** | Se muestran accuracies de alrededor de 99% en one-shot de Omniglot y 55% a 68% en mini-ImageNet, y se anuncia que en homework 1 se implementará un meta-learner black-box. |
| [1:01:59](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=3719s) | **Omniglot y ejemplo one-shot en pizarrón** | Se describe el dataset Omniglot, con muchas clases y pocos ejemplos por clase, y se recorre paso a paso un ejemplo de one-shot 3-way con support set, query set y labels. |
| [1:08:23](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=4103s) | **Task augmentation y shots en meta-entrenamiento** | Se discute si las tareas deben limitarse a un alfabeto, cómo la augmentation genera más tareas y por qué conviene entrenar con la misma cantidad de shots que en test, con la excepción de los RNN. |
| [1:14:34](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=4474s) | **Caso de uso, hiper-redes y cantidad de tareas** | Se da un ejemplo real de clasificar caracteres de un alfabeto nuevo con pocos datos, se cuestionan las hiper-redes por sus inductive biases y se responde cuántas tareas hacen falta. |
| [1:18:48](https://www.youtube.com/watch?v=wO4Re8HoNtw&t=4728s) | **Pros y contras del black-box y adelanto** | Se resumen las ventajas de expresividad y facilidad para combinar con RL, y las desventajas de un optimization problem difícil que requiere muchas tareas, y se anuncia que la próxima clase tratará enfoques basados en optimización. |

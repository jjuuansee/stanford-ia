# Lecture 7 - Advanced Meta-Learning Topics

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 6 de 14 · 1 h 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=9vbUydjpZgg)

## Resumen

La clase trata sobre cómo definir tareas para que el meta-learning funcione bien, en especial el problema de la memorización (meta-overfitting), que aparece cuando las etiquetas son consistentes entre tareas. Luego presenta una solución basada en meta-regularización y métodos de meta-learning no supervisado que construyen tareas automáticamente a partir de datos sin etiquetar.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Meta-learning, Memorización (meta-overfitting), Tareas mutuamente excluyentes, Black-box meta-learning, MAML, Métodos no paramétricos (prototypical networks), Meta-regularización, Bayes by Backprop, Divergencia KL, Flujo de información hacia theta, CACTUS (clustering para tareas), UMTRA (aumentos de datos para tareas), Enmascarado de palabras

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9vbUydjpZgg) | **Introducción y plan de la clase** | Se presentan los objetivos: entender cuándo ocurre la memorización en meta-learning y cómo construir tareas automáticamente. |
| [02:10](https://www.youtube.com/watch?v=9vbUydjpZgg&t=130s) | **Recap de enfoques de meta-learning y construcción de tareas** | Se repasan los enfoques black-box, optimization-based y no paramétricos, junto con las formas de construir tareas a partir de datos etiquetados. |
| [05:51](https://www.youtube.com/watch?v=9vbUydjpZgg&t=351s) | **Tareas mutuamente excluyentes y etiquetas consistentes** | Se explica que asignar etiquetas aleatorias por tarea obliga al modelo a usar el training set, mientras que etiquetas consistentes permiten una única función que resuelve todas las tareas, incluida una encuesta a la clase. |
| [17:39](https://www.youtube.com/watch?v=9vbUydjpZgg&t=1059s) | **Memorización en Omniglot y preguntas de la clase** | Se muestra la caída de rendimiento de MAML con etiquetas consistentes, se discute si ocurre en modelos no paramétricos y se responden preguntas sobre el ignorar del training set. |
| [27:03](https://www.youtube.com/watch?v=9vbUydjpZgg&t=1623s) | **Ejemplos de memorización en robótica y pose de objetos** | Se presentan casos de robótica con Meta-World y de predicción de orientación de objetos donde el modelo memoriza en lugar de adaptarse con datos, y se introduce el concepto de meta-overfitting. |
| [31:48](https://www.youtube.com/watch?v=9vbUydjpZgg&t=1908s) | **Flujo de información y meta-regularización con ruido en pesos** | Se plantea que la información puede venir de theta o del training set, y se propone penalizar la información en theta con ruido en los pesos y una KL contra un prior normal. |
| [44:27](https://www.youtube.com/watch?v=9vbUydjpZgg&t=2667s) | **Preguntas sobre dropout, data augmentation y theta** | Se discute si dropout o augmentation ayudan a evitar la memorización y qué representan la media y varianza de theta. |
| [50:16](https://www.youtube.com/watch?v=9vbUydjpZgg&t=3016s) | **Resultados de meta-regularización y garantías PAC-Bayes** | Se muestran mejoras de MAML y de conditional neural processes con meta-regularización, y se menciona la cota de generalización PAC-Bayes que la justifica. |
| [52:23](https://www.youtube.com/watch?v=9vbUydjpZgg&t=3143s) | **Meta-learning sin tareas: planteo y propuesta de tareas** | Se presenta el problema de meta-entrenar solo con datos sin etiquetar y se discute qué distribución de tareas conviene proponer (diversas pero estructuradas). |
| [59:49](https://www.youtube.com/watch?v=9vbUydjpZgg&t=3589s) | **CACTUS: clustering en espacio latente para crear tareas** | Se generan embeddings no supervisados, se agrupan con k-means y cada par de clusters define una tarea de clasificación para meta-learning. |
| [1:04:01](https://www.youtube.com/watch?v=9vbUydjpZgg&t=3841s) | **UMTRA: aumentos de datos con conocimiento de dominio** | Se construyen tareas muestreando imágenes y usando transformaciones que preservan la clase como ejemplos adicionales, con resultados en Omniglot y miniImageNet. |
| [1:08:11](https://www.youtube.com/watch?v=9vbUydjpZgg&t=4091s) | **Preguntas sobre tareas no supervisadas y sus límites** | Se aclara que el objetivo no es un clasificador final sino few-shot en test, y se señalan fallas como muestrear imágenes de la misma clase. |
| [1:12:58](https://www.youtube.com/watch?v=9vbUydjpZgg&t=4378s) | **Texto no etiquetado: language modeling y enmascarado de palabras** | Se comparan el enfoque de language modeling tipo GPT-3 y la construcción de tareas enmascarando palabras, con resultados frente a BERT y métodos supervisados. |
| [1:17:42](https://www.youtube.com/watch?v=9vbUydjpZgg&t=4662s) | **Preguntas sobre dificultad de tareas, beta y resultados** | Se discute cómo elegir pares de palabras de dificultad adecuada, si conviene decaer beta en la regularización y por qué el enfoque no supervisado supera al supervisado en algunas tareas. |
| [1:23:24](https://www.youtube.com/watch?v=9vbUydjpZgg&t=5004s) | **Regresión de pose y combinación de tareas** | Se aclara que la pose se trata como regresión, que los modelos black-box y MAML combinan información de varios ejemplos, y se menciona combinar tareas supervisadas y no supervisadas. |
| [1:26:50](https://www.youtube.com/watch?v=9vbUydjpZgg&t=5210s) | **BERT como baseline fuerte y cierre** | Se señala que BERT es una baseline fuerte aunque el método propuesto mejora en varios casos, y se cierra la clase. |

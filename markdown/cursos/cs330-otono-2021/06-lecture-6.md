# Lecture 6

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 6 de 18 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=yphA6FVmL8g)

## Resumen

La clase trata de cómo definir las tareas (tasks) para que el meta-learning funcione bien. Explica el problema de memorización, que ocurre cuando el modelo ignora los datos de soporte porque las tareas no son mutuamente excluyentes, y propone una solución basada en regularizar los meta-parámetros con ruido. Después muestra cómo construir tareas a partir de datos sin etiquetar, con clustering, data augmentation, enmascaramiento de palabras y detección de cambios en series de tiempo.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** memorización en meta-learning (meta-overfitting), task identifier one-hot, tareas mutuamente excluyentes, shuffling de etiquetas, meta-regularización con ruido sobre los pesos, information bottleneck, divergencia KL con prior gaussiano, reparametrization trick, construcción de tareas no supervisada, CACTUs (clustering para tareas), data augmentation como conocimiento de dominio, detección de puntos de cambio (change point detection)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yphA6FVmL8g) | **Recordatorios de la materia y del tutorial** | Se anuncian la fecha de entrega del Homework 1, la encuesta del proyecto para asignar mentores y el tutorial de variational inference del día siguiente. |
| [01:38](https://www.youtube.com/watch?v=yphA6FVmL8g&t=98s) | **Recap de enfoques de meta-learning y tareas** | Se repasan los enfoques black-box, optimization-based y non-parametric, junto con cómo se construyen distribuciones de tareas con clases de imágenes. |
| [04:51](https://www.youtube.com/watch?v=yphA6FVmL8g&t=291s) | **Ejercicios sobre task identifiers y descripciones** | Se analiza qué pasa si el meta-learner recibe un identificador de tarea o una descripción en lenguaje natural, y por qué puede ignorar los datos de entrenamiento y generalizar mal. |
| [11:26](https://www.youtube.com/watch?v=yphA6FVmL8g&t=686s) | **Etiquetas consistentes y memorización** | Se muestra que, si las etiquetas son consistentes entre tareas, un único clasificador resuelve todo sin mirar el support set, con ejemplos de robótica y orientación de objetos. |
| [21:23](https://www.youtube.com/watch?v=yphA6FVmL8g&t=1283s) | **Control del flujo de información en los meta-parámetros** | Se plantea que el modelo debe usar los datos de entrenamiento en lugar de guardar la información en theta, y se propone minimizar la información de theta como aproximación intratable a la mutual information. |
| [31:59](https://www.youtube.com/watch?v=yphA6FVmL8g&t=1919s) | **Regularización de meta-parámetros con ruido** | Se describe la distribución q sobre theta con ruido proporcional a sigma, el prior gaussiano con KL en forma cerrada y el uso del reparametrization trick, comparado con L2. |
| [39:59](https://www.youtube.com/watch?v=yphA6FVmL8g&t=2399s) | **Resultados, comparaciones y cota de generalización** | Se muestran mejoras sobre Omniglot y el problema de posturas frente a MAML, TAML, weight decay y shuffling de etiquetas, junto con una cota de generalización teórica. |
| [41:38](https://www.youtube.com/watch?v=yphA6FVmL8g&t=2498s) | **Resumen: memorización como meta-overfitting** | Se resume la memorización como meta-overfitting análogo al overfitting clásico y se compara la regularización de meta-parámetros con la de hipótesis. |
| [41:38](https://www.youtube.com/watch?v=yphA6FVmL8g&t=2498s) | **Motivación del meta-learning no supervisado** | Se plantea la necesidad de hacer few-shot learning sin tareas etiquetadas y se define la receta de proponer tareas desde datos sin etiquetar para luego aplicar meta-learning. |
| [47:08](https://www.youtube.com/watch?v=yphA6FVmL8g&t=2828s) | **CACTUs: clustering para construir tareas** | Se explica que las tareas deben ser diversas y estructuradas, y se presenta CACTUs, que usa embeddings no supervisados y clustering para armar clasificaciones con MAML y Prototypical Networks. |
| [56:05](https://www.youtube.com/watch?v=yphA6FVmL8g&t=3365s) | **Data augmentation como conocimiento de dominio** | Se muestra cómo armar tareas muestreando imágenes y usando transformaciones que preservan la etiqueta, con resultados en Omniglot y miniImageNet. |
| [58:14](https://www.youtube.com/watch?v=yphA6FVmL8g&t=3494s) | **Tareas desde texto no etiquetado** | Se presentan dos enfoques: formular la tarea como language modeling y construir clasificaciones enmascarando palabras, con comparación contra BERT y otros métodos semi-supervisados. |
| [1:05:39](https://www.youtube.com/watch?v=yphA6FVmL8g&t=3939s) | **Meta-learning sobre series de tiempo sin segmentar** | Se usa change point detection con una creencia recursiva sobre la duración de la tarea, que es diferenciable, para segmentar series de tiempo y adaptarse en línea, con ejemplos en sinusoides y miniImageNet en streaming. |
| [1:11:35](https://www.youtube.com/watch?v=yphA6FVmL8g&t=4295s) | **Cierre y anuncio de la próxima clase** | Se resumen la construcción de tareas, el problema de memorización y las formas de generar tareas sin etiquetas, y se anuncia la clase del lunes sobre Bayesian meta-learning. |

# Self-supervised learning · Lecture 16

**CS229 — Machine Learning (Primavera 2022)** · Clase 16 de 19 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=6N3OAWIsUOU)

## Resumen

La clase presenta self-supervised learning y los foundation models: primero se preentrena una red con datos sin etiquetar y después se adapta a tareas downstream. Recorre linear probe, fine-tuning y SimCLR en visión, y luego los modelos de lenguaje autorregresivos con transformers, cerrando con zero-shot e in-context learning.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** self-supervised learning, foundation models, pre-entrenamiento y adaptación, linear probe, fine-tuning, data augmentation, pares positivos y negativos, pérdida contrastiva (SimCLR), modelado autorregresivo, tokenización y embeddings, softmax y cross-entropy, zero-shot e in-context learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6N3OAWIsUOU) | **Introducción: self-supervised learning y foundation models** | Se plantea el cambio de paradigma hacia el aprendizaje no supervisado a gran escala sobre redes neuronales profundas. |
| [02:11](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=131s) | **Datos sin etiquetar como motor del cambio** | Se explica por qué los datos etiquetados escasean y cómo los datos sin etiquetar, como el texto de internet, permiten escalar el entrenamiento. |
| [04:20](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=260s) | **Pipeline de pre-entrenamiento y adaptación** | Se describe el flujo en dos etapas: preentrenar un modelo general con mucho dato y luego adaptarlo a pocas tareas downstream, con la idea de transferir representaciones. |
| [10:45](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=645s) | **Notación del pre-entrenamiento no supervisado** | Se formaliza el modelo phi de theta como extractor de features aprendido con una pérdida que depende solo de datos sin etiquetar. |
| [14:30](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=870s) | **Adaptación con linear probe y escenarios few-shot** | Se entrena solo una capa lineal W sobre features congeladas y se distinguen los escenarios zero-shot y few-shot según la cantidad de ejemplos downstream. |
| [24:23](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=1463s) | **Fine-tuning frente a linear probe** | Se muestra cómo fine-tuning optimiza también theta, inicializada en el modelo preentrenado, junto con W sobre los datos de la tarea. |
| [28:33](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=1713s) | **Pre-entrenamiento supervisado en visión con ImageNet** | Se explica entrenar una red con etiquetas de ImageNet, descartar la última capa y reutilizar las features para una tarea nueva como detección de cáncer. |
| [34:25](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=2065s) | **Data augmentation y pares positivos** | Se presentan transformaciones como crop, flip y cambios de color que generan vistas de una misma imagen, usadas como pares positivos. |
| [43:33](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=2613s) | **SimCLR y la pérdida contrastiva** | Se describe la pérdida de SimCLR que acerca las representaciones de vistas de una misma imagen y aleja las de imágenes distintas dentro del batch, con una interpretación como clasificación multiclase. |
| [55:46](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=3346s) | **Modelos de lenguaje: tokens y modelado autorregresivo** | Se define el texto como secuencias de tokens y la probabilidad conjunta por regla de la cadena, modelando cada token dado el anterior. |
| [1:02:26](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=3746s) | **Embeddings de palabras y transformer como caja negra** | Se explica que cada token tiene un vector aprendido y que un transformer autorregresivo produce representaciones usando solo tokens previos. |
| [1:08:26](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=4106s) | **Softmax y cross-entropy para predecir el siguiente token** | Se muestra cómo una capa lineal seguida de softmax da la distribución sobre el vocabulario y cómo la pérdida es la cross-entropy de todas las posiciones. |
| [1:15:17](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=4517s) | **Adaptación de LLMs: fine-tuning y zero-shot** | Se plantea adaptar el modelo de lenguaje con fine-tuning o convirtiendo la tarea en una pregunta que el modelo responde generando texto. |
| [1:19:57](https://www.youtube.com/watch?v=6N3OAWIsUOU&t=4797s) | **In-context learning y few-shot en el prompt** | Se muestra cómo concatenar ejemplos en el prompt permite que el modelo aprenda una tarea, como una suma con un símbolo nuevo, sin actualizar sus parámetros. |

# Lecture 9

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 9 de 17 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=4z3ijI9QacE)

## Resumen

Clase de Stanford CS330 sobre cómo construir tareas para meta-learning. Explica el problema de memorization cuando las tareas no son mutuamente exclusivas, cómo mitigarlo con regularización por ruido en los pesos, y cómo generar tareas automáticamente desde datos no etiquetados mediante clustering, augmentations y masked language modeling.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** memorization en meta-learning, construcción de tareas (task construction), tareas mutuamente exclusivas, label shuffling, información mutua, information bottleneck, meta-regularización con ruido en los pesos, Bayes by backprop, cota de generalización, unsupervised meta-learning, CACTUs (clustering de embeddings), masked language modeling

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4z3ijI9QacE) | **Roadmap de la semana y objetivos de la clase** | Se ubica la clase dentro del curso y se fijan los objetivos: entender cuándo ocurre memorization y cómo construir tareas automáticamente. |
| [02:11](https://www.youtube.com/watch?v=4z3ijI9QacE&t=131s) | **Recap de meta-learning y terminología support/query** | Se repasan los conjuntos de meta-train y meta-test, la terminología support y query, y los enfoques black-box, optimization-based y non-parametric. |
| [05:48](https://www.youtube.com/watch?v=4z3ijI9QacE&t=348s) | **Memorization: ejercicios con task identifier y descripciones** | Se analiza qué pasa si el meta-learner recibe un identificador one-hot de la tarea o una descripción en texto, y si puede ignorar el training set. |
| [11:07](https://www.youtube.com/watch?v=4z3ijI9QacE&t=667s) | **Tareas mutuamente exclusivas y label shuffling** | Se muestra que asignar etiquetas aleatorias por tarea obliga a usar el training set, mientras que etiquetas consistentes permiten memorizar y el rendimiento de MAML cae. |
| [18:14](https://www.youtube.com/watch?v=4z3ijI9QacE&t=1094s) | **Casos reales: robótica y orientación de objetos** | Se dan ejemplos donde el modelo puede deducir la tarea desde la imagen inicial, como cerrar un cajón o estimar la orientación canónica de un objeto. |
| [22:23](https://www.youtube.com/watch?v=4z3ijI9QacE&t=1343s) | **Formalización: memorizar en theta vs usar D-train** | Se formula el problema como dos soluciones posibles para minimizar la loss: guardar la información en los parámetros theta o adquirirla desde el support set. |
| [26:38](https://www.youtube.com/watch?v=4z3ijI9QacE&t=1598s) | **Flujo de información y mutual information** | Se plantea maximizar la información mutua entre el support set y la predicción, y se explica por qué es difícil y se opta por minimizar la información en theta. |
| [31:19](https://www.youtube.com/watch?v=4z3ijI9QacE&t=1879s) | **Regularización con ruido en los pesos** | Se introduce un regularizador tipo information bottleneck que agrega ruido gaussiano a theta, relacionado con Bayes by backprop, y se discuten ideas alternativas en las preguntas. |
| [37:29](https://www.youtube.com/watch?v=4z3ijI9QacE&t=2249s) | **Resultados de meta-regularización vs dropout** | Se comparan resultados en Omniglot sin label shuffling y en predicción de pose, donde el ruido en pesos supera a dropout y al ruido en activaciones. |
| [44:20](https://www.youtube.com/watch?v=4z3ijI9QacE&t=2660s) | **Cota de generalización, MDL y cierre de memorization** | Se presenta una cota de generalización que justifica el regularizador, se lo relaciona con la regularización clásica y el principio MDL, y se propone revisar proyectos propios. |
| [50:06](https://www.youtube.com/watch?v=4z3ijI9QacE&t=3006s) | **Construcción de tareas no supervisadas: criterios** | Se introduce la receta de meta-learning no supervisado y se discuten los criterios de diversidad y estructura que deben cumplir las tareas generadas. |
| [54:22](https://www.youtube.com/watch?v=4z3ijI9QacE&t=3262s) | **Tareas por clustering en embeddings (CACTUs)** | Se generan tareas N-way muestreando clusters de un espacio de embeddings aprendido sin etiquetas, y luego se corre meta-learning sobre esas tareas. |
| [59:45](https://www.youtube.com/watch?v=4z3ijI9QacE&t=3585s) | **Resultados de CACTUs con MAML y prototypical networks** | Se muestran los resultados en miniImageNet frente a baselines no supervisados y se discute cuánto depende el método del clustering inicial. |
| [1:05:02](https://www.youtube.com/watch?v=4z3ijI9QacE&t=3902s) | **Tareas por augmentations en imágenes** | Se construyen tareas aplicando transformaciones que preservan la etiqueta, como traslación o pixel dropout en Omniglot, y se comparan con CACTUs. |
| [1:08:10](https://www.youtube.com/watch?v=4z3ijI9QacE&t=4090s) | **Tareas de texto con masked language modeling** | Se generan tareas de clasificación desde texto sin etiquetar, usando language modeling o enmascarar palabras, y se muestran resultados frente a BERT y multitask. |
| [1:13:30](https://www.youtube.com/watch?v=4z3ijI9QacE&t=4410s) | **Cierre: few-shot vs fine-tuning y preguntas** | Se resume la diferencia entre estos métodos y el pre-training con fine-tuning de la clase anterior, y se responde si con más datos de test conviene fine-tuning. |

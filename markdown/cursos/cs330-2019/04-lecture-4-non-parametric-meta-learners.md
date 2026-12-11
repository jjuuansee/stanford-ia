# Lecture 4 - Non-Parametric Meta-Learners

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 4 de 14 · 1 h 06 min · [Ver en YouTube](https://www.youtube.com/watch?v=bc-6tzTyYcM)

## Resumen

La clase retoma el meta-learning basado en optimización (MAML): su interpretación como inferencia bayesiana jerárquica, variantes para aprender priors y learning rates, y cómo calcular el meta-gradiente sin diferenciar todo el proceso interno. Luego introduce los métodos no paramétricos para few-shot learning (Siamese networks, matching networks y prototypical networks) y cierra comparando los tres enfoques según expresividad, consistencia e incertidumbre.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** MAML, fine-tuning, inferencia bayesiana jerárquica, estimación MAP, early stopping como prior gaussiano, backpropagation a través de optimizadores internos, teorema de la función implícita, aproximación de Jacobiano por identidad (first-order MAML), learning rates aprendidos por capa, Siamese networks, matching networks, prototypical networks, expresividad y consistencia, incertidumbre en few-shot learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bc-6tzTyYcM) | **Logística del curso y plan de la clase** | Se anuncian entregas de homework, la encuesta de preferencias para el poster session, el proyecto final y el temario de la clase. |
| [02:11](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=131s) | **Repaso: fine-tuning y MAML** | Se recuerda que el pre-entrenamiento puede optimizarse para fine-tuning con pocos datos, y que MAML aprende una inicialización efectiva evaluando el resultado tras adaptar en cada tarea. |
| [03:49](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=229s) | **MAML como inferencia bayesiana jerárquica** | Se interpreta a los meta-parámetros como prior de las tareas, y el gradient descent con early stopping como estimación MAP con un prior gaussiano centrado en la inicialización. |
| [09:07](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=547s) | **Priors explícitos y adaptación sobre features aprendidas** | Se presentan variantes con regularización gaussiana explícita hacia los meta-parámetros, regresión bayesiana sobre features y métodos que resuelven ridge, logistic regression o SVM en el inner loop. |
| [11:14](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=674s) | **Arquitecturas y desafíos de estabilidad en MAML** | Se muestra que MAML se beneficia de arquitecturas profundas y angostas halladas con búsqueda de arquitectura, y se discuten learning rates aprendidos por capa y context variables para mejorar la estabilidad. |
| [15:33](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=933s) | **Backprop costosa y meta-gradiente implícito** | Se propone aproximar el Jacobiano con la identidad como atajo y luego derivar el meta-gradiente con el teorema de la función implícita, lo que evita guardar toda la trayectoria de optimización. |
| [29:37](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=1777s) | **Balance de los métodos basados en optimización** | Se resumen sus ventajas (inductive bias inicial, consistencia, expresividad y modularidad) y sus limitaciones (second-order optimization y alto costo de cómputo y memoria). |
| [31:44](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=1904s) | **Métodos no paramétricos: motivación y métricas** | Se justifica usar nearest neighbors en el meta-test porque funcionan bien con pocos datos, y se muestra que la distancia L2 falla en imágenes, por lo que conviene aprender la métrica. |
| [34:23](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=2063s) | **Siamese networks y matching networks** | Se describe cómo una red Siamese aprende a decidir si dos imágenes son de la misma clase, y cómo matching networks entrena un embedding para que la predicción por vecinos más cercanos sea precisa en tareas N-way. |
| [42:24](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=2544s) | **Prototypical networks** | Se agrupan los embeddings de cada clase en un prototipo promedio y se clasifica el test por softmax sobre distancias a esos prototipos, con el algoritmo que se implementa en el homework. |
| [45:35](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=2735s) | **Extensiones: relation networks, mixturas y GNNs** | Se presentan variantes que aprenden la métrica de comparación, usan varios prototipos por clase para distribuciones multimodales y aplican message passing con graph neural networks. |
| [47:16](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=2836s) | **Hibridación de enfoques en el grafo computacional** | Se ve cada método como un grafo computacional con más o menos estructura (gradient descent, nearest neighbors, black-box) y se muestran híbridos como condicionar el modelo y hacer gradient descent en un espacio latente. |
| [52:40](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=3160s) | **Expresividad y consistencia de los algoritmos** | Se define la expresividad como capacidad de representar procedimientos de aprendizaje y la consistencia como resolver la tarea con suficientes datos, y se explica por qué importan para generalizar fuera de distribución. |
| [58:21](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=3501s) | **Comparación de black-box, optimización y no paramétricos** | Se evalúan los tres enfoques en expresividad, consistencia, eficiencia, facilidad de combinación y escalado a K grande, concluyendo que la elección depende del caso de uso. |
| [1:04:46](https://www.youtube.com/watch?v=bc-6tzTyYcM&t=3886s) | **Incertidumbre y cierre de la clase** | Se plantea la importancia de la incertidumbre para active learning y RL, se anticipa que la próxima clase verá enfoques bayesianos, y se recuerdan las entregas y la presentación de estudiantes del miércoles. |

# Lecture 5

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 5 de 17 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=Gj5SEpFIv8I)

## Resumen

La clase repasa el problema de meta-learning y presenta la optimización basada en gradiente (MAML): en lugar de usar una red recurrente como black-box, se meta-entrena una inicialización de parámetros para que unos pocos pasos de gradient descent generalicen bien a tareas nuevas. Después deriva el meta-gradiente con Hessian-vector products, compara el enfoque con black-box (incluido el distribution shift y la expresividad) y cierra con desafíos prácticos y un caso de estudio de clasificación de cobertura de suelo en imágenes satelitales.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** meta-learning, few-shot learning, MAML (model-agnostic meta-learning), inner loop y outer loop, meta-gradiente, Hessian-vector product, black-box meta-learning, fine-tuning, distribution shift, first-order MAML, learning rate interna, expresividad de la inner loop

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Gj5SEpFIv8I) | **Introducción y repaso del problema de meta-learning** | Se recuerda el setup de meta-learning con tareas de entrenamiento y de test, usando como ejemplo la clasificación 5-way con pocos ejemplos. |
| [02:43](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=163s) | **Del black-box a la optimización anidada** | Se plantea reemplazar la red recurrente por gradient descent dentro del proceso de meta-entrenamiento, motivado por el fine-tuning y el objetivo de buscar una buena inicialización. |
| [07:57](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=477s) | **Algoritmo de MAML paso a paso** | Se recorre el algoritmo con el ejemplo de 3-way 1-shot: muestreo de tareas, inner loop con un paso de gradiente y actualización de theta desde el error en el test set. |
| [11:55](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=715s) | **Preguntas sobre meta-entrenamiento e intuición geométrica** | Se aclara la relación entre phi_i y theta, la diferencia con black-box, el olvido entre tareas y la intuición del paisaje de parámetros con el learning rate grande. |
| [19:43](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=1183s) | **Preguntas sobre learning rate, labels y regularización** | Se discute si se pueden usar hiperparámetros optimizados, cómo entran las labels en la loss del inner loop, la elección del learning rate por capa y si conviene regularizar. |
| [26:39](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=1599s) | **Meta-test, nombre de MAML y resultados empíricos** | En meta-test se hace fine-tuning desde theta con la misma cantidad de pasos que en meta-entrenamiento; se explica por qué se llama model-agnostic y se muestran resultados en miniImageNet. |
| [33:20](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=2000s) | **Hessian-vector products y costo de segundo orden** | Se explica cómo aproximar un Hessian-vector product con dos evaluaciones de gradiente, evitando construir la Hessiana completa. |
| [38:11](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=2291s) | **Derivación del meta-gradiente y múltiples pasos internos** | Se deriva el meta-gradiente de MAML con la regla de la cadena, se ve que aparecen Hessian-vector products y se analiza cómo cambia el cálculo con varios pasos de gradiente en la inner loop. |
| [47:57](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=2877s) | **Preguntas sobre labels y diferencias con black-box** | Se aclara que black-box también usa labels, que en tareas de clasificación conviene randomizar la asignación de labels entre tareas y que en regresión se mantienen. |
| [51:36](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=3096s) | **Comparación conceptual y distribution shift en Omniglot** | Se ve a ambos métodos como grafos de cómputo similares y, en experimentos con digitos deformados, MAML generaliza mejor que SNAIL y MetaNetworks porque incluye gradient descent. |
| [58:54](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=3534s) | **Expresividad teórica de MAML** | Se presenta el resultado que dice que una red profunda con un paso de gradiente puede aproximar cualquier algoritmo de aprendizaje, junto con sus supuestos y la idea de que la loss debe conservar información sobre el label. |
| [1:02:05](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=3725s) | **Desafíos de inestabilidad y costo, y trucos para resolverlos** | Se revisan la inestabilidad del bi-level optimization, el aprendizaje del learning rate, la aproximación first-order, optimizar solo la última capa, el implicit function theorem y BOIL. |
| [1:10:04](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=4204s) | **Pros y contras frente a black-box** | Se destacan el buen sesgo inductivo inicial, la buena extrapolación y la model-agnosticism de MAML, frente a su costo de cómputo y memoria por el segundo orden. |
| [1:11:39](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=4299s) | **Caso de estudio: cobertura de suelo en imágenes satelitales** | Se presenta un caso real donde cada región del mundo es una tarea, y MAML supera a random init y a pre-training en segmentación con pocos datos del target. |
| [1:16:31](https://www.youtube.com/watch?v=Gj5SEpFIv8I&t=4591s) | **Cierre y logística de la semana** | Se resume lo visto, se anuncian los temas de los próximos días (meta-learning no paramétrico, unsupervised pre-training) y se recuerda entregar el formulario del proyecto y el homework el miércoles. |

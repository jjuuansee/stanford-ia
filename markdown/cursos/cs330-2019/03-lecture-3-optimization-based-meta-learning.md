# Lecture 3 - Optimization-Based Meta-Learning

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 3 de 14 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=v7otSgpTc0Q)

## Resumen

La clase cubre la formulación probabilística del meta-learning y cómo evaluarlo con few-shot learning sobre Omniglot. Luego compara dos familias de algoritmos: los métodos black-box, que usan una red para producir los parámetros de adaptación, y los basados en optimización, como MAML, que adaptan con gradient descent y derivan el meta-gradiente con Hessian-vector products.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Meta-learning, Few-shot learning, N-way K-shot, Omniglot, Enfoque black-box, Vector de contexto h, MAML, Fine-tuning, Inicialización como prior, Meta-gradiente, Hessian-vector product, Inducción de gradient descent

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=4s) | **Logística del curso y recordatorios** | Se anuncian la fecha de entrega del Homework 1, las presentaciones de papers de esa semana y el plan de la clase. |
| [01:07](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=67s) | **Recap de la formulación probabilística del meta-learning** | Se repasa la idea de aprender meta-parámetros que resumen los datos de meta-entrenamiento para resolver tareas nuevas con pocos datos. |
| [03:44](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=224s) | **Omniglot y evaluación de few-shot learning** | Se presenta el dataset Omniglot, se explica el formato 5-way 1-shot y cómo armar train y test sets por tarea. |
| [09:10](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=550s) | **Multitarea vs. meta-learning y formulación mecanística** | Se distingue el objetivo de multitask learning del de meta-learning y se define la función f que toma un dataset de entrenamiento y un input de test. |
| [14:43](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=883s) | **Receta general de algoritmos de meta-learning** | Se propone una receta en dos pasos: elegir la forma de la función que infiere parámetros por tarea y optimizar los meta-parámetros con optimizadores estándar. |
| [16:21](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=981s) | **Objetivo y algoritmo de los métodos black-box** | Una red con parámetros theta produce los parámetros phi por tarea a partir del train set, y se entrena con maximum likelihood sobre los test sets del meta-train. |
| [27:42](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=1662s) | **Vector de contexto h y relación con LSTMs** | Se explica cómo, en lugar de producir todos los parámetros, la red genera un vector h de estadísticas suficientes que se usa para predecir, con vínculo al estado oculto de un LSTM. |
| [32:37](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=1957s) | **Arquitecturas para black-box: LSTM, NTM, atención y convoluciones** | Se repasan opciones como LSTMs, Neural Turing Machines, redes invariantes a permutaciones con agregación y SNAIL, con resultados en Omniglot y miniImageNet. |
| [35:18](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=2118s) | **Estado de Omniglot y conexiones con neurociencia** | Se comenta que el benchmark está casi saturado, que el split original es más exigente y que hay ideas inspiradas en neurociencia como slow y fast weights. |
| [39:03](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=2343s) | **Pros y contras del enfoque black-box** | Se destaca su alta expresividad y facilidad de combinar con otros problemas, pero se señala que necesitan muchos datos de meta-entrenamiento para aprender a aprender desde cero. |
| [41:51](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=2511s) | **Inicialización como prior y fine-tuning** | Se motiva el enfoque basado en optimización con pre-entrenamiento y fine-tuning, prácticas comunes como learning rates bajos o congelar capas, y el problema de no pasar información de la tarea. |
| [54:36](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=3276s) | **MAML: optimizar la inicialización para adaptarse rápido** | Se define el objetivo de MAML de optimizar parámetros iniciales para que pocos pasos de fine-tuning den buen desempeño en los test sets de cada tarea. |
| [1:01:30](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=3690s) | **Derivación del meta-gradiente y Hessian-vector products** | En la pizarra se deriva el meta-gradiente con la regla de la cadena, se ve que aparecen Hessianos y que con varios pasos internos no hacen falta derivadas de orden superior. |
| [1:13:01](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=4381s) | **Comparación MAML vs. black-box y robustez fuera de distribución** | Se muestra que MAML como grafo de cómputo mezcla componentes de ambos enfoques y que extrapola mejor cuando las tareas de test se alejan de las de meta-entrenamiento. |
| [1:17:16](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=4636s) | **Expresividad de MAML y su inductive bias** | Se argumenta que, con una función f suficientemente profunda, MAML puede representar cualquier función que pueda representar un método black-box, bajo supuestos suaves. |
| [1:19:29](https://www.youtube.com/watch?v=v7otSgpTc0Q&t=4769s) | **Cierre y plan para la próxima clase** | Se anuncian las presentaciones de aplicaciones de meta-learning del miércoles y los temas del lunes: más optimización basada en meta-learning y métodos no paramétricos. |

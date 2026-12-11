# Lecture 10

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 10 de 17 · 1 h 05 min · [Ver en YouTube](https://www.youtube.com/watch?v=tCGS5I9ow0k)

## Resumen

La clase de Yoonho Lee (TA de CS330) explica por qué los métodos de meta-learning como MAML dejan de escalar cuando el grafo de cómputo interno es muy grande, y muestra qué se puede meta-optimizar (learning rates, optimizers, losses, datasets, arquitecturas). Después presenta dos familias de soluciones para escalar: truncated backpropagation y optimización sin gradientes con evolution strategies, además de algunos métodos alternativos como implicit differentiation y forward-mode differentiation.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Meta-learning a gran escala, MAML, Backpropagation directo sobre el grafo de cómputo, Costo de memoria del grafo interno, Meta-parámetros (learning rates, initialización, optimizers), Learned loss functions, Dataset distillation, Learned optimizers, Neural architecture search, Truncated backpropagation, Evolution strategies, Gradient checkpointing, Implicit differentiation, Forward-mode differentiation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tCGS5I9ow0k) | **Motivación: priors data-driven y escalado del meta-learning** | Se ubican los métodos de aprendizaje entre priors diseñados a mano y priors aprendidos de datos, y se plantea si el meta-learning realmente escala con más datos. |
| [03:48](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=228s) | **Plan de la clase y objetivos** | Se presenta la agenda: motivar la meta-optimización a gran escala, ver aplicaciones y dos enfoques para escenarios grandes. |
| [04:20](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=260s) | **Backprop directo y costo de memoria del grafo** | Se explica que MAML, las redes black-box y los métodos no paramétricos construyen un grafo completo y hacen backprop a través de él, con memoria proporcional al tamaño del grafo. |
| [07:35](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=455s) | **Cuándo el grafo interno es demasiado grande** | Se identifican como problemas el tamaño de la red, la cantidad de pasos de gradiente y los casos con optimización de segundo orden, como meta-meta-learning. |
| [10:17](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=617s) | **Meta-parámetros: learning rates, optimizers, losses y datasets** | Se muestra que casi cualquier componente del loop interno puede ser un meta-parámetro, incluyendo la función de pérdida, el optimizador y el dataset sintético, con una discusión sobre accuracy como proxy de la cross entropy. |
| [19:22](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=1162s) | **Aplicaciones: hyperparams, distillation, optimizers y NAS** | Se repasan hyperparameter optimization, dataset distillation con matching de gradientes, learned optimizers que se entrenan a sí mismos y neural architecture search con RNN. |
| [25:04](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=1504s) | **Preguntas sobre optimizadores aprendidos y generalización** | Se aclara que el optimizador se aprende junto con el entrenamiento, se resetea el loop interno y la generalización surge de optimizar el loss del outer loop después de varios pasos. |
| [28:49](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=1729s) | **Grafos desenrollados y backprop truncado** | Se visualiza el grafo desenrollado de parámetros, se muestra que los meta-parámetros comparten el mismo problema de cadena larga y se introduce el truncated backpropagation con un horizonte T. |
| [32:38](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=1958s) | **Trade-off de T: sesgo, dependencias largas y memoria** | Se discute que T chico ignora dependencias de largo plazo y es sesgado, mientras T grande da gradientes correctos pero consume más memoria. |
| [34:15](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=2055s) | **Implementación de detach y dependencias de largo plazo** | Se explica cómo aplicar detach a los parámetros viejos en un RNN o en el inner loop de MAML, y qué significa una dependencia de largo plazo entre el primer y el último paso. |
| [38:09](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=2289s) | **Evolution strategies: idea y ejemplo con learning rates** | Se describe la búsqueda sin gradientes por muestreo de poblaciones, selección de los mejores y actualización de la media y la varianza, con un ejemplo optimizando learning rates. |
| [44:36](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=2676s) | **ES en alta dimensión, mínimos locales y loops anidados** | Se explica por qué ES no sirve para millones de parámetros, cómo mitigar mínimos locales con un término de exploración y si se puede usar en el inner o en el outer loop. |
| [48:23](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=2903s) | **Costo de memoria: ES frente a backprop y checkpointing** | Se compara que ES necesita una sola copia de los parámetros mientras backprop guarda todo el grafo, y se menciona gradient checkpointing como compromiso entre memoria y tiempo. |
| [51:36](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=3096s) | **Tamaño de población, Gaussian processes y ventajas de ES** | Se discute la relación entre el tamaño de la población y la dimensión, se compara con Gaussian processes y se destaca la paralelización y la compatibilidad con operaciones no diferenciables. |
| [56:57](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=3417s) | **Implicit differentiation y forward-mode differentiation** | Se presentan dos alternativas: diferenciar la condición de optimalidad sin guardar el grafo, y forward-mode differentiation, que no requiere almacenar todo pero tiene costo cuadrático. |
| [59:06](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=3546s) | **Resumen de la clase y objetivos alcanzados** | Se recapitulan la motivación, las aplicaciones, truncated backprop y ES, y se abre la ronda de preguntas. |
| [1:00:08](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=3608s) | **Preguntas: enfoques greedy y soluciones degeneradas** | Se discute si fijar los primeros pasos y optimizar los siguientes equivale a truncated backprop, y el riesgo de soluciones degeneradas donde los pasos posteriores no hacen nada. |
| [1:03:59](https://www.youtube.com/watch?v=tCGS5I9ow0k&t=3839s) | **Preguntas: reutilizar learning rates al cambiar el modelo** | Se responde que conviene reutilizar los hiperparámetros optimizados como punto de partida si el cambio del modelo es chico, y empezar de cero si el cambio es grande. |

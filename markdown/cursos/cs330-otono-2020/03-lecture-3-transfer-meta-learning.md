# Lecture 3 - Transfer & Meta-Learning

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 3 de 14 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=xFzvwTugIto)

## Resumen

La clase presenta transfer learning, con foco en fine-tuning como método dominante, y luego introduce meta-learning: su formulación con tareas que se extraen de una misma distribución y la idea de aprender a aprender con pocos ejemplos. Después desarrolla el enfoque black box adaptation, donde una red neuronal produce los parámetros o un vector de contexto para una tarea nueva, y discute sus ventajas y limitaciones.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** transfer learning, fine-tuning, multi-task learning, meta-learning, few-shot learning, k-shot y n-way, support set y query set, distribución de tareas IID, black box adaptation, meta-parámetros theta, zero-shot generalization, Omniglot

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xFzvwTugIto) | **Objetivos de la clase: transfer y meta-learning** | Se anuncian los temas del día: transfer learning, fine-tuning, la formulación de meta-learning y el enfoque black box. |
| [01:06](https://www.youtube.com/watch?v=xFzvwTugIto&t=66s) | **Multi-task vs transfer learning y casos de uso** | Se define transfer learning como resolver una tarea objetivo tras una fuente sin acceso a sus datos, y se discuten ejemplos como robots, sim-to-real, hospitales y privacidad. |
| [07:29](https://www.youtube.com/watch?v=xFzvwTugIto&t=449s) | **Fine-tuning y fuentes de pre-entrenamiento** | Se explica fine-tuning como hacer gradient descent desde pesos preentrenados, con resultados en ImageNet y ejemplos de pre-entrenamiento con lenguaje y modelos no supervisados. |
| [11:13](https://www.youtube.com/watch?v=xFzvwTugIto&t=673s) | **Buenas prácticas de fine-tuning y búsqueda de hiperparámetros** | Se revisan learning rates menores, capas tempranas con tasas más bajas, congelamiento de capas, reinicialización de la última capa y métodos para buscar hiperparámetros. |
| [14:53](https://www.youtube.com/watch?v=xFzvwTugIto&t=893s) | **Transfer vs generalización y zero-shot** | Se distingue entre probar un modelo directamente en un contexto nuevo (zero-shot) y hacer fine-tuning, y se comenta la intuición detrás de usar learning rates bajos en modelos de lenguaje. |
| [17:31](https://www.youtube.com/watch?v=xFzvwTugIto&t=1051s) | **Imágenes de distinto tamaño y tamaño del dataset** | Se discuten formas de adaptar imágenes de otra dimensión y cómo el fine-tuning rinde peor con pocos ejemplos, mostrando curvas de error según el número de datos. |
| [22:13](https://www.youtube.com/watch?v=xFzvwTugIto&t=1333s) | **Formulación de meta-learning y ejemplo few-shot** | Se presentan las visiones mecanística y probabilística, y un ejemplo de clasificación few-shot con un conjunto de entrenamiento chico y tareas previas con la misma estructura. |
| [29:36](https://www.youtube.com/watch?v=xFzvwTugIto&t=1776s) | **Ejemplos de tareas y cantidad necesaria de tareas** | Se dan ejemplos de tareas (dígitos, filtros de spam, especies, robots) y se discute cuántas tareas hacen falta, con Omniglot como referencia de unas 1000 tareas. |
| [38:13](https://www.youtube.com/watch?v=xFzvwTugIto&t=2293s) | **Terminología k-shot, n-way y distribución de tareas** | Se definen support set, query set, k-shot y n-way, y se discute qué significa una distribución de tareas y cómo se parametriza. |
| [45:04](https://www.youtube.com/watch?v=xFzvwTugIto&t=2704s) | **Meta-learning vs transfer y qué cuenta como tarea** | Se compara la fuente de datos previa en transfer (una tarea) con meta-learning (varias tareas de una distribución) y se discute el agrupamiento de tareas y el negative transfer. |
| [50:29](https://www.youtube.com/watch?v=xFzvwTugIto&t=3029s) | **Omniglot y otros benchmarks de meta-learning** | Se describe el dataset Omniglot, su contraste con MNIST, los enfoques bayesianos previos y otros benchmarks como ImageNet, CUB, CelebA y predicción de moléculas. |
| [54:43](https://www.youtube.com/watch?v=xFzvwTugIto&t=3283s) | **Vista supervisada del meta-learning y receta general** | El problema se reformula como aprender una función que toma un dataset y un dato nuevo, con dos decisiones: la forma del learner y cómo optimizar sus meta-parámetros. |
| [57:48](https://www.youtube.com/watch?v=xFzvwTugIto&t=3468s) | **Black box adaptation: entrenamiento con tareas** | Una red produce los parámetros phi_i de otra red a partir del train set de cada tarea, se entrena con el test set y se explica el bucle con mini-batches y gradientes por la regla de la cadena. |
| [1:07:20](https://www.youtube.com/watch?v=xFzvwTugIto&t=4040s) | **Pattern matching y permutaciones del support set** | Se aclara que el modelo puede aprender a comparar ejemplos más que a entender la imagen, y se discute cómo lidiar con el orden de los ejemplos del support set. |
| [1:10:59](https://www.youtube.com/watch?v=xFzvwTugIto&t=4259s) | **Vector h como estadístico suficiente** | Para escalar, la red produce un vector oculto h con información contextual de la tarea en lugar de todos los parámetros, similar a los vectores z_i de multi-task. |
| [1:13:36](https://www.youtube.com/watch?v=xFzvwTugIto&t=4416s) | **Arquitecturas: LSTM, feed-forward y promedio** | Se comparan LSTM, neural Turing machines, redes feed-forward con promedio (invariantes a permutaciones) y atención con convoluciones, que logran cerca de 99% en Omniglot 5-way. |
| [1:16:19](https://www.youtube.com/watch?v=xFzvwTugIto&t=4579s) | **Pros y contras del enfoque black box** | Se resume que el método es expresivo y flexible, pero complejo de optimizar, sensible a hiperparámetros y poco eficiente en datos de meta-entrenamiento; se anticipa el enfoque de optimización de la clase siguiente. |

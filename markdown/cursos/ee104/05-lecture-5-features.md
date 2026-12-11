# Lecture 5 - features

**EE104 — Introduction to Machine Learning** · Clase 5 de 19 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=FcWpqMTz9jk)

## Resumen

La clase explica cómo convertir datos crudos (campos de distintos tipos, como texto, imágenes o categorías) en vectores mediante feature maps, para que los algoritmos puedan usarlos. Recorre técnicas como estandarización, transformaciones log, one-hot embeddings, word2vec y VGG16, y cierra con feature engineering, donde la validación es el único criterio para decidir qué features conviene usar.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** feature map (phi y psi), embedding fiel por similitud, estandarización (z-score), transformación log, one-hot embedding, reduced one-hot embedding, word2vec, VGG16 y transfer learning, winsorization / saturación, interacciones entre features, cuantización (binning), feature engineering validado por datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FcWpqMTz9jk) | **Introducción: del dato crudo al vector** | Se retoma el tema de predictores y evaluación y se plantea que el primer paso para construir un predictor es embeber los datos en vectores. |
| [00:38](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=38s) | **Registros, campos y tipos de datos** | Se define formalmente un record con sus campos y tipos, usando como ejemplo la descripción de una casa para predecir su precio. |
| [04:45](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=285s) | **Feature maps phi y psi y embeddings fieles** | Se introducen los feature maps que llevan entradas y salidas a vectores, y el criterio de que la distancia en el espacio refleje la similitud real. |
| [06:53](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=413s) | **Embeddings de tipos simples: booleanos, color, geo y tiempo** | Se muestran formas de codificar números, booleanos, colores, posiciones en el globo y días de la semana de manera que preserven la similitud. |
| [14:47](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=887s) | **Word2vec: embeddings automáticos de palabras** | Se presenta word2vec, un embedding de 300 dimensiones entrenado con texto, y se muestran agrupamientos semánticos y analogías como king - man + woman ≈ queen. |
| [19:33](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=1173s) | **VGG16: embedding de imágenes y transfer learning** | Se describe VGG16, una red entrenada con ImageNet que mapea imágenes a vectores de 4096 dimensiones, y se muestra que las distancias agrupan caras y vehículos, reutilizándola en otra tarea. |
| [27:23](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=1643s) | **Estandarización z-score y transformación log** | Se explica por qué conviene centrar y escalar los valores a varianza unitaria y aplicar log cuando los valores abarcan muchos órdenes de magnitud. |
| [34:38](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=2078s) | **Ejemplo: predicción del precio de casas** | Se aplica log y estandarización al precio y a las features de área y dormitorios, se construye un predictor lineal y se interpreta el coeficiente en términos de multiplicación del precio. |
| [40:33](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=2433s) | **Polinomios y funciones lineales por tramos** | Se usan embeddings polinómicos y pares u+ y u- para que un predictor lineal en las features produzca funciones no lineales o lineales por tramos, con sus nudos. |
| [47:07](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=2827s) | **Variables categóricas y one-hot embedding** | Se define el dato categórico, se presenta el one-hot embedding con vectores base canónicos y su variante reducida, con el booleano como ejemplo. |
| [53:58](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=3238s) | **Categorías ordinales y escala Likert** | Se distingue el dato ordinal del categórico, se muestra la escala Likert y se compara embeberla en reales o como one-hot. |
| [55:41](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=3341s) | **Feature engineering: la validación decide** | Se plantea que no hay una respuesta teórica sobre qué features usar, y que solo la validación con datos no vistos permite comparar alternativas. |
| [59:36](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=3576s) | **Transformaciones de features individuales** | Se presentan estandarización, potencias, transformación gamma, winsorization o saturación y la función sat(x) como transformaciones de una sola feature. |
| [1:04:55](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=3895s) | **Interacciones entre features mediante productos** | Se crean productos y máximos de pares de features para modelar interacciones, con un ejemplo de síntomas booleanos y su interpretación en la regresión lineal. |
| [1:07:45](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=4065s) | **Cuantización o binning de valores reales** | Se parte la recta real en intervalos definidos por bordes b1 a bk y se embebe cada valor como one-hot de su bin, siempre validando si mejora el predictor. |
| [1:10:04](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=4204s) | **Pipelines de feature engineering** | Se explica cómo componer varias transformaciones (embedding, estandarización, polinomios, binning, winsorization) en un pipeline que produce el embedding final. |
| [1:11:09](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=4269s) | **Generación automática de features desde los datos** | Se contrasta el diseño manual, basado en experiencia y prueba y error, con features aprendidas como word2vec, VGG16, PCA y redes neuronales. |
| [1:13:28](https://www.youtube.com/watch?v=FcWpqMTz9jk&t=4408s) | **Resumen: features, validación y mapas aprendidos** | Se resume que todos los features se mapean a vectores, que el feature engineering se elige por validación y que los mapas pueden derivarse de los datos en vez de diseñarse a mano. |

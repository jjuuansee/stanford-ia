# Statistical Learning: 10.1 Introduction to Neural Networks

**STATS-PY — Statistical Learning with Python** · Clase 72 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=jJb2qytbcNg)

## Resumen

La clase presenta las redes neuronales desde sus orígenes hasta el deep learning: primero explica la arquitectura de una red feedforward con una capa oculta, las funciones de activación y el entrenamiento por mínimos cuadrados. Después aplica el modelo al dataset MNIST de dígitos manuscritos, con softmax y cross-entropy, y compara su rendimiento con regresión logística y LDA.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** red neuronal feedforward, capa oculta (hidden layer), función de activación ReLU, función sigmoid, no linealidad, MNIST, softmax, cross-entropy, one-hot encoding, sobreajuste (overfitting), dropout, regularización ridge

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jJb2qytbcNg) | **Del nombre deep learning a sus raíces de los 80** | Se presenta el curso y se explica que deep learning es un nuevo nombre para las redes neuronales, populares desde los 80 y con conferencias como NeurIPS y Snowbird. |
| [00:30](https://www.youtube.com/watch?v=jJb2qytbcNg&t=30s) | **Auge, olvido y resurgimiento de las redes** | Se describe cómo las SVM, random forests y boosting relegaron a las redes, hasta que reaparecieron alrededor de 2010 por el cómputo, los datos y el software. |
| [01:33](https://www.youtube.com/watch?v=jJb2qytbcNg&t=93s) | **Pioneros de la disciplina y anécdotas personales** | Se mencionan LeCun, Hinton y Bengio, premio Turing 2019, y los relatos de los presentadores sobre Bell Labs y Toronto. |
| [02:36](https://www.youtube.com/watch?v=jJb2qytbcNg&t=156s) | **Red feedforward de una capa y su diagrama** | Se introduce la red de una capa oculta con capa de entrada, activaciones ocultas y salida, y se aclara que las activaciones no son observadas. |
| [03:42](https://www.youtube.com/watch?v=jJb2qytbcNg&t=222s) | **Activaciones ocultas y funciones sigmoid y ReLU** | Las activaciones son transformaciones no lineales de combinaciones lineales de las entradas, y se comparan la sigmoid, usada antes, y la ReLU, más popular hoy. |
| [05:21](https://www.youtube.com/watch?v=jJb2qytbcNg&t=321s) | **Por qué la no linealidad es necesaria** | Si las activaciones fueran lineales, toda la red colapsaría en un único modelo lineal, por lo que las activaciones funcionan como features aprendidas. |
| [05:53](https://www.youtube.com/watch?v=jJb2qytbcNg&t=353s) | **Entrenamiento: suma de cuadrados y muchos parámetros** | El ajuste minimiza la suma de cuadrados como en regresión, y se destaca que las redes tienen una gran cantidad de parámetros entre capas. |
| [06:59](https://www.youtube.com/watch?v=jJb2qytbcNg&t=419s) | **Dataset MNIST y normalización de imágenes** | Se presenta MNIST como banco de prueba clásico: imágenes de 28x28 en escala de grises, con píxeles alineados para que tengan el mismo significado. |
| [08:33](https://www.youtube.com/watch?v=jJb2qytbcNg&t=513s) | **Clasificación multiclase y red 256-128-10** | Se define el problema de 10 clases con 784 entradas, una red de 256 y 128 unidades ocultas y 235.146 parámetros, lo que genera dudas sobre el sobreajuste. |
| [09:34](https://www.youtube.com/watch?v=jJb2qytbcNg&t=574s) | **Parámetros, sobreajuste y conexiones totales** | Se comenta que hay más parámetros que observaciones y se dibuja el diagrama de la red totalmente conectada, con pesos entre cada par de capas. |
| [10:35](https://www.youtube.com/watch?v=jJb2qytbcNg&t=635s) | **Historia: una capa oculta vs. redes profundas** | Se cuenta cómo los teoremas de aproximación llevaron a usar una sola capa oculta durante décadas, y se defiende el uso de redes profundas con más capas. |
| [12:08](https://www.youtube.com/watch?v=jJb2qytbcNg&t=728s) | **Capa de salida con softmax** | La capa de salida transforma las 10 activaciones en probabilidades entre 0 y 1 que suman 1, usando la misma función que la regresión logística multiclase. |
| [13:11](https://www.youtube.com/watch?v=jJb2qytbcNg&t=791s) | **One-hot encoding y cross-entropy** | Las etiquetas se codifican como vectores one-hot (dummy variables), y el ajuste minimiza la log-verosimilitud negativa, también llamada cross-entropy. |
| [14:15](https://www.youtube.com/watch?v=jJb2qytbcNg&t=855s) | **Resultados comparados con métodos clásicos** | Las redes logran 2,3% y 1,8% de error, frente a 7,2% de la regresión logística multinomial y 12,7% de LDA. |
| [14:47](https://www.youtube.com/watch?v=jJb2qytbcNg&t=887s) | **Regularización y riesgo de sobreentrenar el test** | Se mencionan la regularización ridge y dropout como claves del buen rendimiento, y se advierte que MNIST está muy trabajado y el test set podría estar sobreajustado. |

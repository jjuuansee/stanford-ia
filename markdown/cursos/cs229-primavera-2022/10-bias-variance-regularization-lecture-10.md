# Bias - Variance, Regularization · Lecture 10

**CS229 — Machine Learning (Primavera 2022)** · Clase 10 de 19 · 1 h 30 min · [Ver en YouTube](https://www.youtube.com/watch?v=7AQYw5FOVcw)

## Resumen

La clase arranca con un repaso rápido de backpropagation y después introduce la generalización: cómo se comporta un modelo con datos no vistos, medido por el generalization gap. Explica overfitting y underfitting, la descomposición del error en bias y variance con un ejemplo de regresión polinomial, y cierra con el fenómeno de double descent, que contradice la curva U clásica en deep learning.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Backpropagation (repaso del forward y backward pass), Training loss vs. test loss, Generalization gap, Overfitting, Underfitting, Bias (sesgo, falta de expresividad), Variance (sensibilidad a los datos de entrenamiento), Trade-off bias-variance, Double descent (model-wise y data-wise), Norma L2 de theta como medida de complejidad, Regularización explícita e implícita, Validation set para elegir la complejidad del modelo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7AQYw5FOVcw) | **Repaso de backpropagation con forward y backward pass** | Se repasa el flujo hacia adelante de la red y el cálculo de derivadas hacia atrás usando los tres lemas vistos en la clase anterior. |
| [05:20](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=320s) | **Panorama de generalización y training vs. test loss** | Se presenta el objetivo de la clase, se define el test loss sobre datos nuevos y se explica por qué no sirve elegir theta mirando el conjunto de test. |
| [15:33](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=933s) | **Overfitting y underfitting con ejemplo cuadrático** | Con un dataset casi cuadrático se muestra cómo un modelo que ajusta perfecto el entrenamiento puede generalizar mal, y cómo el underfitting implica error alto también en train. |
| [21:52](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=1312s) | **Bias: definición y ejemplo con modelo lineal** | Se introduce la descomposición del test error en bias y variance y se muestra que un modelo lineal tiene bias alto porque su familia no puede representar una cuadrática, aunque haya infinitos datos. |
| [35:02](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=2102s) | **Variance con polinomio de grado 5 y overfitting** | Un polinomio de grado 5 ajusta los cuatro puntos con error cero pero cambia mucho al redibujar los datos, lo que muestra alta variance y overfitting al ruido. |
| [44:17](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=2657s) | **Mitigación de la variance: más datos y modelos más simples** | Se muestra que con más datos del mismo distribution el polinomio de grado 5 se aproxima a la cuadrática verdadera, y se discute si el optimizador siempre encuentra la mejor solución. |
| [52:16](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=3136s) | **Cómo se estiman bias y variance en la práctica** | Se aclara que bias y variance no se pueden calcular exactamente porque no se conoce el ground truth, así que en la práctica se sospecha de bias cuando hay underfitting en train. |
| [54:25](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=3265s) | **Resumen de bias, variance y curva U del error** | Se resume que el bias viene de la falta de expresividad del modelo y la variance de la combinación entre pocos datos y modelos complejos, y se arma la curva U del test error. |
| [58:22](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=3502s) | **Elegir la complejidad del modelo y preguntas sobre ground truth** | Se explica que el punto óptimo depende del ground truth y de la cantidad de datos, con un ejemplo donde una relación casi lineal favorece un modelo simple. |
| [1:02:10](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=3730s) | **Selección con validation set y límites del análisis formal** | Se aclara que en la práctica la complejidad se elige con un validation set, que la descomposición formal es clara para square loss pero difícil para cross-entropy y que los detalles están en la sección 8.1 de las notas. |
| [1:05:22](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=3922s) | **Double descent: model-wise y regimen overparametrizado** | Se presenta el fenómeno en el que el test error vuelve a bajar cuando el número de parámetros supera al número de datos, contrario a la curva U clásica, con contexto histórico desde los 90 y su redescubrimiento reciente. |
| [1:11:13](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=4273s) | **Data-wise double descent** | Se muestra que al aumentar la cantidad de datos el test error puede subir alrededor de n igual a d y luego bajar, y se discute en qué casos aparece el pico y cuándo no. |
| [1:15:37](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=4537s) | **Explicaciones del pico: norma de theta y regularización** | Se atribuye el pico a algoritmos como gradient descent que producen una norma de theta muy grande cuando n es cercano a d, y se muestra que agregar regularización reduce ese pico. |
| [1:26:51](https://www.youtube.com/watch?v=7AQYw5FOVcw&t=5211s) | **Por qué no hay ascenso: regularización implícita** | Se explica que aun con muchos parámetros el modelo generaliza porque el optimizador tiene un sesgo implícito hacia normas chicas, un tema que se retomará en la próxima clase. |

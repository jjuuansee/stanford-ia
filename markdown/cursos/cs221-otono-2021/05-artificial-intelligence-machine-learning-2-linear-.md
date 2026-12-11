# Artificial Intelligence & Machine Learning 2 - Linear Regression

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 5 de 60 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=nEWNNt2KmfQ)

## Resumen

La clase presenta la regresión lineal por mínimos cuadrados, desde su origen histórico con la órbita de Ceres hasta el marco de tres decisiones de diseño: clase de hipótesis, función de pérdida y algoritmo de optimización. Luego desarrolla gradient descent con un ejemplo numérico a mano y una implementación en Python con numpy.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** least squares, clase de hipótesis, feature map y feature vector, weight vector, score (w · φ(x)), squared loss, residual, training loss, gradient descent, step size (eta), gradiente de la pérdida, separación entre problema y algoritmo de optimización

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nEWNNt2KmfQ) | **Origen histórico: Ceres, Gauss y least squares** | Se cuenta cómo Gauss predijo la órbita de Ceres con mínimos cuadrados, método que Legendre publicó antes. |
| [01:43](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=103s) | **Marco de aprendizaje y tres decisiones de diseño** | Se describe el flujo de datos de entrenamiento, learning algorithm y predictor, y las tres preguntas: hipótesis, pérdida y optimización. |
| [02:46](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=166s) | **Clase de hipótesis: predictores lineales con feature vector** | Se define f_w(x) = w · φ(x) con φ(x) = (1, x), el weight vector, el score y la clase de todos los predictores lineales. |
| [05:59](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=359s) | **Función de pérdida: squared loss y training loss** | Se mide qué tan bueno es un predictor con el residual al cuadrado, se promedia sobre el training set y se visualiza la pérdida en función de w. |
| [09:11](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=551s) | **Formulación del problema de optimización e idea de follow your nose** | Se plantea minimizar el training loss y se introduce gradient descent como moverse en sentido opuesto al gradiente. |
| [11:17](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=677s) | **Cálculo del gradiente de la pérdida cuadrática** | Se deriva el gradiente como residual por feature vector, y se interpreta que es cero cuando la predicción coincide con el target. |
| [13:24](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=804s) | **Ejemplo numérico de gradient descent a mano** | Se parte de w = (0, 0) con step size 0.1, se calcula la primera actualización y se muestra la convergencia hacia (1, 0.57). |
| [15:33](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=933s) | **Implementación de gradient descent en Python con numpy** | Se codifican los ejemplos, el training loss, su gradiente y un gradient descent genérico, y se verifica que converge al clasificador esperado. |
| [20:27](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=1227s) | **Separar el problema de optimización del algoritmo** | Se destaca que gradient descent es un algoritmo general que no depende de machine learning, y que el problema especifica qué resolver sin decir cómo. |
| [21:28](https://www.youtube.com/watch?v=nEWNNt2KmfQ&t=1288s) | **Resumen: hipótesis, pérdida y optimización** | Se repasan las tres decisiones de diseño, con linear predictors, squared loss y gradient descent, y se anticipan hinge loss, zero-one loss y redes neuronales. |

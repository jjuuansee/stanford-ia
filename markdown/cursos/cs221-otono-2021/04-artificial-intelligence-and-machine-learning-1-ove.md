# Artificial Intelligence and Machine Learning 1 - Overview

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 4 de 60 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=mtrYwgIrRNk)

## Resumen

La clase es una introducción al machine learning y a los modelos reflex-based (clasificadores lineales y redes neuronales con inferencia rápida), con las tareas de clasificación binaria, regresión y structured prediction. Después presenta la hoja de ruta del módulo: entrenamiento con gradient descent y SGD, redes neuronales con backpropagation, aprendizaje no supervisado y generalización.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** reflex-based models, predictor, clasificación binaria, label, regresión, structured prediction, gradient descent, stochastic gradient descent, backpropagation, differentiable programming, K-means, generalización, cross validation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=5s) | **Qué es machine learning y modelos reflex-based** | Se define el machine learning como convertir datos en modelos para hacer inferencias, y se introducen los modelos reflex-based, de inferencia rápida y feedforward. |
| [00:37](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=37s) | **Clasificación binaria y ejemplos de aplicación** | Se explica el predictor y la clasificación binaria con etiquetas +1/-1, con ejemplos de detección de fraude, moderación de comentarios tóxicos y física del bosón de Higgs. |
| [02:11](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=131s) | **Regresión y diferencia con clasificación** | Se presenta la regresión, donde la salida es un número real, con ejemplos de mapeo de pobreza, precio de casas y tiempos de llegada, y se contrasta con la clasificación, donde la salida es discreta. |
| [03:17](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=197s) | **Structured prediction: traducción, diálogo y segmentación** | Se describe la structured prediction, donde la salida es un objeto complejo (traducción, diálogo, image captioning, segmentación de imágenes), y se muestra que puede descomponerse en una secuencia de problemas de clasificación multiclase. |
| [04:51](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=291s) | **Hoja de ruta: modelos lineales y SGD** | Se presenta el plan del módulo empezando por regresión y clasificación con modelos lineales entrenados con gradient descent, y luego stochastic gradient descent como alternativa más rápida. |
| [05:21](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=321s) | **Hoja de ruta: features, redes y backpropagation** | Se anticipa cómo llevar los modelos lineales más lejos con features no lineales y feature templates, luego las redes neuronales con no linealidades aprendidas y el cálculo automático de gradientes con backpropagation. |
| [05:52](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=352s) | **Hoja de ruta: differentiable programming y K-means** | Se introduce differentiable programming como generalización de las redes neuronales para armar modelos complejos con bloques, y después el aprendizaje no supervisado con el algoritmo K-means para clustering. |
| [06:23](https://www.youtube.com/watch?v=mtrYwgIrRNk&t=383s) | **Generalización y buenas prácticas de validación** | Se plantea la pregunta de cuándo un modelo entrenado generaliza a nuevos ejemplos, y se cierra con buenas prácticas como cross validation para hacer machine learning en la práctica. |

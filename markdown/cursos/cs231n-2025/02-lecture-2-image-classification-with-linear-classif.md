# Lecture 2: Image Classification with Linear Classifiers

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 2 de 18 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=pdqofxJeBN8)

## Resumen

Clase introductoria sobre clasificación de imágenes con enfoques data-driven. Se explican los desafíos de la clasificación, el algoritmo k-nearest neighbor con hiperparámetros y cross-validation, y luego los clasificadores lineales con la loss softmax / cross-entropy.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** image classification, semantic gap, data-driven approach, nearest neighbor, distancia L1 y L2, hiperparámetros, cross-validation, CIFAR10, linear classifier, matriz de pesos W y bias, softmax, cross-entropy / KL divergence

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pdqofxJeBN8) | **Introducción y plan de la clase** | Se repasa el syllabus y se anuncian los temas de hoy: data-driven approaches, k-nearest neighbor y linear classification. |
| [01:43](https://www.youtube.com/watch?v=pdqofxJeBN8&t=103s) | **La tarea de image classification** | Se define la tarea de asignar una etiqueta predefinida a una imagen y se muestra que una imagen es un tensor de números (800x600x3). |
| [04:30](https://www.youtube.com/watch?v=pdqofxJeBN8&t=270s) | **Semantic gap y desafíos de variación** | Cambios de punto de vista, iluminación, clutter, escala, oclusión, deformación y variación intraclase hacen difícil reconocer objetos. |
| [11:32](https://www.youtube.com/watch?v=pdqofxJeBN8&t=692s) | **De reglas hard-coded al enfoque data-driven** | Se contrasta el intento de codificar reglas con edge detectors con el paradigma de recolectar datos, entrenar y predecir. |
| [16:55](https://www.youtube.com/watch?v=pdqofxJeBN8&t=1015s) | **Nearest neighbor y distancia L1** | Se implementa train/predict de nearest neighbor con distancia L1 y se analiza su costo: O(1) en train y O(n) en predicción. |
| [25:55](https://www.youtube.com/watch?v=pdqofxJeBN8&t=1555s) | **k-NN, regiones de decisión y L1 vs L2** | Se visualizan las particiones del espacio, el efecto del voto mayoritario con k y las diferencias geométricas entre L1 y L2. |
| [35:33](https://www.youtube.com/watch?v=pdqofxJeBN8&t=2133s) | **Hiperparámetros, validación y cross-validation** | Se discuten malas y buenas formas de elegir hiperparámetros: train, test, validation set y cross-validation de cinco folds. |
| [41:27](https://www.youtube.com/watch?v=pdqofxJeBN8&t=2487s) | **k-NN en CIFAR10 y sus limitaciones** | Se muestran resultados en CIFAR10 (~28% con k=7) y por qué las distancias sobre píxeles no son buenas opciones. |
| [46:17](https://www.youtube.com/watch?v=pdqofxJeBN8&t=2777s) | **Linear classifier: enfoque paramétrico** | Se introduce f(x)=Wx+b con W de 10x3072, y se explica que es el bloque base de las redes neuronales. |
| [50:00](https://www.youtube.com/watch?v=pdqofxJeBN8&t=3000s) | **Viewpoints algebraico, visual y geométrico** | Se interpreta el clasificador lineal como scores, templates por clase e hiperplanos, y se muestran casos no separables linealmente. |
| [55:27](https://www.youtube.com/watch?v=pdqofxJeBN8&t=3327s) | **Loss function y softmax** | Se plantea la necesidad de una loss para elegir W y se convierten los scores (logits) en probabilidades con softmax. |
| [1:00:54](https://www.youtube.com/watch?v=pdqofxJeBN8&t=3654s) | **Negative log likelihood, KL y cross-entropy** | Se define la loss como -log de la probabilidad de la clase correcta y se conecta con maximum likelihood, KL divergence y cross-entropy. |
| [1:05:11](https://www.youtube.com/watch?v=pdqofxJeBN8&t=3911s) | **Preguntas sobre valores de la loss** | Se analiza el rango de la loss (de 0 a infinito) y que al inicializar vale log C, unos 2.3 para 10 clases. |

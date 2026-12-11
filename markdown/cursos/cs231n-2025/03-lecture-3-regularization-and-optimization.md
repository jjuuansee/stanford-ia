# Lecture 3: Regularization and Optimization

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 3 de 18 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=dyNGd06MWn4)

## Resumen

Clase de CS231N sobre regularización y optimización. Se recapitula el clasificador lineal y la loss, se explican la regularización L1/L2 y el descenso por gradiente, y se desarrollan SGD, momentum, RMSProp, Adam/AdamW, learning rate schedules y optimización de segundo orden.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Regularización L1 y L2, Softmax / cross-entropy loss, Loss landscape, Gradiente numérico vs analítico, Stochastic gradient descent, Momentum, RMSProp, Adam y AdamW, Learning rate schedules (cosine, warmup), Linear scaling rule, Saddle points y condition number, Optimización de segundo orden (Hessian)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dyNGd06MWn4) | **Recap: clasificación de imágenes y k-NN** | Se repasan la tarea de image classification, el semantic gap, los desafíos (iluminación, oclusión, intraclass variation) y k-nearest neighbors con distancias L1/L2 y validation set. |
| [05:23](https://www.youtube.com/watch?v=dyNGd06MWn4&t=323s) | **Recap: clasificador lineal y sus tres vistas** | Se retoma el clasificador lineal con imagen aplanada de 3072 valores, matriz W y bias, visto desde lo algebraico, como templates y geométricamente. |
| [09:30](https://www.youtube.com/watch?v=dyNGd06MWn4&t=570s) | **Loss function y data loss** | Se explica cómo medir qué tan bueno es un W mediante la loss promedio sobre el dataset y la loss Softmax/cross-entropy. |
| [11:43](https://www.youtube.com/watch?v=dyNGd06MWn4&t=703s) | **Regularización: intuición y Occam's razor** | Se introduce el término de regularización y el hiperparámetro lambda para rendir peor en train pero mejor en datos no vistos. |
| [15:26](https://www.youtube.com/watch?v=dyNGd06MWn4&t=926s) | **Regularización L1 vs L2** | Se comparan L2 (pesos pequeños y repartidos) y L1 (pesos esparsos), con un ejercicio con pesos W1 y W2 y el resumen del uso de Softmax más regularización. |
| [24:22](https://www.youtube.com/watch?v=dyNGd06MWn4&t=1462s) | **Optimización y loss landscape** | Se presenta la analogía del paisaje de la loss y se descarta la búsqueda aleatoria frente a seguir la pendiente. |
| [27:34](https://www.youtube.com/watch?v=dyNGd06MWn4&t=1654s) | **Gradientes: numérico vs analítico** | Se define la derivada y el gradiente, se comparan el gradiente numérico y el analítico y se menciona el gradient check. |
| [33:48](https://www.youtube.com/watch?v=dyNGd06MWn4&t=2028s) | **Gradient descent y SGD** | Se explica el algoritmo de gradient descent, los criterios de parada y la versión estocástica con mini batches y epochs. |
| [38:02](https://www.youtube.com/watch?v=dyNGd06MWn4&t=2282s) | **Problemas de SGD: valles, saddle points y ruido** | Se muestran la mala condición (high condition number), los mínimos locales, los saddle points en alta dimensión y el ruido del muestreo. |
| [43:17](https://www.youtube.com/watch?v=dyNGd06MWn4&t=2597s) | **SGD con momentum** | Se introduce la velocidad como promedio de gradientes pasados y cómo ayuda con mínimos locales, saddle points y ruido. |
| [49:37](https://www.youtube.com/watch?v=dyNGd06MWn4&t=2977s) | **RMSProp y escalado por elemento** | Se explica el escalado elemento a elemento dividiendo por la raíz del gradiente al cuadrado acumulado, con pasos más cortos en direcciones empinadas. |
| [53:49](https://www.youtube.com/watch?v=dyNGd06MWn4&t=3229s) | **Adam, bias correction y AdamW** | Se combinan momentum y RMSProp en Adam, se explica la corrección de bias del primer paso y la diferencia con AdamW (weight decay). |
| [58:58](https://www.youtube.com/watch?v=dyNGd06MWn4&t=3538s) | **Learning rate y schedules** | Se discuten learning rates altos y bajos, step decay, cosine decay, decay lineal, linear warmup y la linear scaling rule con el batch size. |
| [1:03:39](https://www.youtube.com/watch?v=dyNGd06MWn4&t=3819s) | **Optimización de segundo orden y consejos** | Se presenta la aproximación cuadrática con el Hessian, por qué no se usa en redes grandes y recomendaciones prácticas (Adam/AdamW con warmup y cosine). |
| [1:07:22](https://www.youtube.com/watch?v=dyNGd06MWn4&t=4042s) | **Adelanto: redes neuronales y no linealidades** | Se anticipa la próxima clase con dos matrices de pesos y una no linealidad ReLU para separar datos no linealmente separables. |

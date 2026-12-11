# Statistical Learning: 10.Py Single Layer Model: Hitters Data

**STATS-PY — Statistical Learning with Python** · Clase 79 de 108 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=-ZHEnz-emcQ)

## Resumen

La clase es el lab del capítulo 10 y muestra cómo armar un modelo de deep learning con torch y PyTorch Lightning, en lugar de scikit-learn. Usa el dataset Hitters para predecir un valor numérico y compara el error de una red de una sola capa con el de regresión lineal y lasso. Al final se evalúa el modelo y se grafica el error por epoch.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** torch y PyTorch Lightning, nn.Module y subclases en Python, forward pass, nn.Linear y ReLU, dropout, nn.Sequential, TensorDataset y mini-batches, SimpleDataModule (ISLP), función de pérdida (squared error), stochastic gradient descent, epochs y Trainer, mean absolute error (MAE)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-ZHEnz-emcQ) | **Introducción al lab de deep learning con torch** | Se presenta el capítulo 10 como problemas supervisados con torch en lugar de scikit-learn, y se revisan los imports y los helpers de PyTorch Lightning incluidos en ISLP. |
| [03:41](https://www.youtube.com/watch?v=-ZHEnz-emcQ&t=221s) | **Datos Hitters y modelos de referencia lineales** | Se arman X e Y con model spec y el split de entrenamiento y test, y se compara el MAE de la regresión lineal (259) con el del lasso estandarizado (257). |
| [05:47](https://www.youtube.com/watch?v=-ZHEnz-emcQ&t=347s) | **Definición de la red con clases en Python** | Se explica cómo crear HittersModel como subclase de nn.Module, con el método __init__ para la arquitectura y el método forward para el cálculo de la predicción. |
| [08:31](https://www.youtube.com/watch?v=-ZHEnz-emcQ&t=511s) | **Forward pass y resumen de la arquitectura** | Se describe la capa oculta de 50 unidades con ReLU y dropout, se cuentan los parámetros (unas 1.000 en la primera capa) y se usa summary para ver la forma de cada capa. |
| [11:43](https://www.youtube.com/watch?v=-ZHEnz-emcQ&t=703s) | **Empaquetado de datos para torch** | Los arrays de NumPy se convierten en datasets de tensores y se pasan por SimpleDataModule, con batches de tamaño 32 y un conjunto de validación opcional. |
| [14:25](https://www.youtube.com/watch?v=-ZHEnz-emcQ&t=865s) | **Función de pérdida y entrenamiento con SGD** | Se define la pérdida de error cuadrático para regresión y se configura el Trainer con 50 epochs y un callback que registra la pérdida en cada epoch. |
| [15:58](https://www.youtube.com/watch?v=-ZHEnz-emcQ&t=958s) | **Evaluación del modelo y curvas de error** | El MAE de test baja a 229, mejor que los 257 y 259 de los modelos lineales, y se grafica el error por epoch para comparar entrenamiento y validación. |
| [17:00](https://www.youtube.com/watch?v=-ZHEnz-emcQ&t=1020s) | **Cierre: del NumPy a una red de una capa** | Se resume el flujo completo: arrays de NumPy, datasets de tensores, modelo de una capa, entrenamiento con SGD y evaluación. |

# Artificial Intelligence & Machine Learning 4 - Stochastic Gradient Descent

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 7 de 60 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=bl2WgBLH0tI)

## Resumen

El video explica por qué gradient descent es lento cuando el dataset es grande y presenta stochastic gradient descent (SGD), que actualiza los pesos con cada ejemplo en lugar de con el promedio de todos. Discute cómo elegir el step size, implementa SGD en Python sobre un dataset sintético de un millón de ejemplos y muestra que converge más rápido aunque cada actualización sea menos precisa.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** gradient descent, stochastic gradient descent (SGD), training loss como promedio de pérdidas por ejemplo, costo de una actualización con dataset grande, step size (eta), step size constante vs decreciente (1/t), epoch, trade-off cantidad vs calidad de las actualizaciones, datos sintéticos con ground truth, gradiente de la pérdida por ejemplo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bl2WgBLH0tI) | **Gradient descent y su costo con datasets grandes** | Repasa la training loss como promedio de las pérdidas por ejemplo y explica que cada paso de gradient descent recorre todo el dataset, lo que lo vuelve lento. |
| [01:41](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=101s) | **Stochastic gradient descent: actualizar por cada ejemplo** | Describe SGD como una actualización por cada ejemplo dentro de cada epoch, con más updates a cambio de cada uno menos preciso. |
| [02:44](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=164s) | **Elección del step size (eta)** | Explica que eta debe ser mayor o igual a 0, que valores chicos dan estabilidad y valores grandes avanzan más rápido, y compara un step size constante con uno decreciente 1/t. |
| [04:21](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=261s) | **Preparación del código: de GD a SGD** | Copia el código de gradient descent de la clase anterior como punto de partida para implementar SGD en Python. |
| [05:25](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=325s) | **Dataset sintético generado desde un peso verdadero** | Genera un millón de ejemplos a partir de un trueW secreto con ruido, para poder verificar si el algoritmo recupera el ground truth. |
| [07:02](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=422s) | **Gradient descent batch sobre el millón de ejemplos** | Corre gradient descent sobre el dataset completo y muestra que cada gradiente recorre el millón de ejemplos, por lo que avanza lento. |
| [08:09](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=489s) | **Interfaz con pérdida y gradiente por ejemplo** | Modifica la interfaz para que el objetivo exponga la pérdida y el gradiente de un ejemplo individual indexado por i. |
| [09:43](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=583s) | **Implementación de SGD con step size 1/√t** | Escribe el algoritmo que recorre los n ejemplos en cada epoch, actualiza los pesos por ejemplo y usa un step size que decrece con el número de updates. |
| [12:25](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=745s) | **Ejecución de SGD y convergencia rápida** | Corre SGD tras corregir errores de sintaxis y muestra que los pesos se acercan al óptimo ya en la primera pasada de datos, más que con muchas rondas de gradient descent. |
| [13:58](https://www.youtube.com/watch?v=bl2WgBLH0tI&t=838s) | **Resumen: cantidad de updates por encima de la calidad** | Resume la diferencia entre GD y SGD y concluye que en este caso importa la cantidad de actualizaciones más que la calidad de cada gradiente, cerrando el módulo. |

# Statistical Learning: 6.7 The Lasso

**STATS-PY — Statistical Learning with Python** · Clase 46 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=0tfPuddPhEY)

## Resumen

La clase presenta el lasso, una variante de la regresión ridge que usa una penalización L1 (valor absoluto) en lugar de L2 (suma de cuadrados). Esa diferencia hace que algunos coeficientes queden exactamente en cero, lo que da modelos sparse y selección de variables a la vez. Se explica la geometría que lo produce y se compara con ridge en escenarios densos y dispersos.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Lasso, Penalización L1, Regresión ridge, Sparsity (modelos sparse), Selección de variables, Parámetro de regularización lambda, Forma de restricción (budget), Geometría de la solución (diamante vs círculo), Compromiso sesgo-varianza, Validación cruzada, Optimización convexa, Glmnet

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0tfPuddPhEY) | **Motivación: limitación de la regresión ridge** | Se recuerda que ridge no pone coeficientes en cero y se presenta el lasso como alternativa para encogerlos. |
| [00:33](https://www.youtube.com/watch?v=0tfPuddPhEY&t=33s) | **Penalización L1 frente a L2** | Se explica que el lasso cambia la suma de cuadrados por la suma de valores absolutos, llamada norma L1. |
| [01:04](https://www.youtube.com/watch?v=0tfPuddPhEY&t=64s) | **Sparsity y selección de variables** | El lasso puede dejar coeficientes exactamente en cero si lambda es suficientemente grande, lo que produce modelos sparse. |
| [02:08](https://www.youtube.com/watch?v=0tfPuddPhEY&t=128s) | **Origen, popularidad y optimización convexa** | Se cuenta que el método es de 1996 y ganó popularidad por los avances en optimización convexa y el cómputo actual. |
| [03:16](https://www.youtube.com/watch?v=0tfPuddPhEY&t=196s) | **Glmnet y ejemplo con datos de crédito** | Se presenta glmnet en R y se muestran los coeficientes estandarizados en función de lambda sobre el dataset Credit. |
| [04:46](https://www.youtube.com/watch?v=0tfPuddPhEY&t=286s) | **Motivación práctica: tests con pocos genes** | Un ejemplo médico muestra por qué interesa un modelo que use solo unas pocas variables en lugar de decenas de miles. |
| [06:21](https://www.youtube.com/watch?v=0tfPuddPhEY&t=381s) | **Formulación con restricción de presupuesto** | El problema del lasso se reescribe como minimizar la RSS con una cota sobre la norma L1, relacionándolo con multiplicadores de Lagrange. |
| [08:25](https://www.youtube.com/watch?v=0tfPuddPhEY&t=505s) | **Geometría: por qué el lasso produce ceros** | Con dos coeficientes, las esquinas del rombo de restricción hacen que la solución caiga sobre un eje y quede un coeficiente en cero. |
| [11:39](https://www.youtube.com/watch?v=0tfPuddPhEY&t=699s) | **Comparación de sesgo, varianza y error con datos densos** | Cuando el modelo verdadero no es sparse, el lasso no supera a ridge en error cuadrático medio. |
| [13:16](https://www.youtube.com/watch?v=0tfPuddPhEY&t=796s) | **Comparación con modelo verdadero sparse** | Cuando solo dos predictores son relevantes, el lasso tiene mejor error que ridge, y se usa R² de entrenamiento como eje comparable. |
| [14:21](https://www.youtube.com/watch?v=0tfPuddPhEY&t=861s) | **Conclusión: cuándo elegir lasso o ridge** | Se concluye que depende de si el modelo real es denso o sparse, y que conviene comparar ambos con validación cruzada. |

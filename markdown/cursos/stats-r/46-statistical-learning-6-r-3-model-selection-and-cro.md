# Statistical Learning: 6.R.3 Model Selection and Cross-Validation

**STATS-R — Statistical Learning with R** · Clase 46 de 104 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=x7b9gmP-L7Q)

## Resumen

Segunda parte de la serie de model selection: se usa validación cruzada de 10 folds (k-fold) sobre el dataset Hitters en R Markdown. Se asignan folds aleatorios, se entrena regsubsets en cada fold, se predice con el método predict propio para cada tamaño de subconjunto y se promedia el error. El resultado se grafica como curva de RMSE, que resulta más suave que la del validation set y sugiere modelos de 11 o 12 variables.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Model selection, Cross-validation (10-fold), Folds aleatorios, regsubsets, Best subsets regression, predict method personalizado, Mean squared error (MSE), Root mean squared error (RMSE), Validation set, Hitters dataset, Set seed

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:01](https://www.youtube.com/watch?v=x7b9gmP-L7Q&t=1s) | **Repaso de métodos de selección de modelos** | Se recuerdan best subsets, forward stepwise, validation set y el estadístico CP, y se anuncia que ahora se usará cross-validation. |
| [00:35](https://www.youtube.com/watch?v=x7b9gmP-L7Q&t=35s) | **Presentación del R Markdown y la validación cruzada** | Se explica por qué se usa R Markdown para combinar texto y comandos, y se introduce el encabezado de selección de modelos por cross-validation con 10 folds. |
| [01:06](https://www.youtube.com/watch?v=x7b9gmP-L7Q&t=66s) | **Asignación aleatoria de folds a las observaciones** | Se fija la semilla 11 y se crea un vector de folds del 1 al 10 mezclado con sample, con tamaños casi iguales por fold para las 263 observaciones de Hitters. |
| [02:41](https://www.youtube.com/watch?v=x7b9gmP-L7Q&t=161s) | **Bucle doble: entrenamiento por fold y predicción** | Para cada fold k se entrena regsubsets con los datos fuera de k y, para cada tamaño de subconjunto i, se predicen los datos del fold k usando el predict propio. |
| [04:22](https://www.youtube.com/watch?v=x7b9gmP-L7Q&t=262s) | **Cálculo y promedio de errores por tamaño de modelo** | Se calcula el MSE de cada fold y cada tamaño, se promedia por columnas y se toma la raíz para obtener el RMSE. |
| [04:53](https://www.youtube.com/watch?v=x7b9gmP-L7Q&t=293s) | **Gráfico de la curva de validación cruzada** | Se grafica el RMSE por tamaño de modelo, se compara con la curva del validation set y se concluye que conviene un modelo de 11 o 12 variables. |

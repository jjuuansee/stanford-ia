# Statistical Learning: 7.Py Polynomial Regressions and Step Functions

**STATS-PY — Statistical Learning with Python** · Clase 56 de 108 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=_0omkfNiU2c)

## Resumen

Lab del capítulo 7 sobre modelado no lineal y modelos aditivos. Se repasa la regresión polinómica sobre salarios en función de la edad, se decide el grado comparando con el estadístico S de ANOVA y se pasa a predecir si un trabajador gana más de 250.000 con regresión logística. El cierre se centra en leer los gráficos de ajuste logístico.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** pygam y modelos aditivos generalizados (GAM), BSplines y NaturalSplines, Regresión polinómica, Grado del polinomio, Estadístico S de ANOVA, Cross validation, Variable categórica (education), Regresión logística y GLM binomial, Clasificación binaria (high earners), Bandas de error estándar, Jitter en el eje x, Transparencia (alpha) en scatter plots

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_0omkfNiU2c) | **Introducción al lab y librerías nuevas** | Se presenta el capítulo 7 y se mencionan los imports nuevos: pygam para GAM, los transformers de splines de ISLP y las funciones BS y NS. |
| [01:04](https://www.youtube.com/watch?v=_0omkfNiU2c&t=64s) | **Dataset de salarios: wage en función de la edad** | Se describe el dataset de salarios del mid-Atlantic, con la edad como variable principal y la educación como otra feature. |
| [01:35](https://www.youtube.com/watch?v=_0omkfNiU2c&t=95s) | **Ajuste de polinomio de grado 4 y gráficos del efecto** | Se ajusta una regresión polinómica de grado 4 con bandas de error, usando una función de graficado auxiliar y transparencia en los puntos para mostrar la densidad. |
| [03:11](https://www.youtube.com/watch?v=_0omkfNiU2c&t=191s) | **Elegir el grado del polinomio con ANOVA** | Se usa cross validation como alternativa y se compara la mejora del ajuste al subir el grado con el estadístico S de ANOVA, que muestra mejoras grandes hasta el cuadrático y poco aporte del cuarto grado. |
| [04:43](https://www.youtube.com/watch?v=_0omkfNiU2c&t=283s) | **Edad junto con education como variable categórica** | Se incorpora education como feature categórica y se repite la tabla ANOVA para ver cómo mejora el ajuste de la edad al aumentar su complejidad. |
| [05:47](https://www.youtube.com/watch?v=_0omkfNiU2c&t=347s) | **Clasificación de high earners con regresión logística** | Se pasa de predecir el salario a predecir si gana más de 250.000, usando GLM con familia binomial en lugar de mínimos cuadrados ordinarios. |
| [06:51](https://www.youtube.com/watch?v=_0omkfNiU2c&t=411s) | **Lectura del gráfico logístico: ejes, jitter e incertidumbre** | Se explica el eje y truncado, las marcas de edad de los high earners y de los salarios de los low earners, el jitter en x y por qué las bandas se ensanchan en los extremos con pocos datos. |

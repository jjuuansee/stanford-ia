# Statistical Learning: 7.R.2 Splines and GAMs

**STATS-R — Statistical Learning with R** · Clase 53 de 104 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=RkSrnBBx8sg)

## Resumen

El video explica cómo ajustar funciones no lineales en R con splines cúbicos de nudos fijos y smoothing splines, controlando la flexibilidad con grados de libertad o validación cruzada. Después presenta los modelos aditivos generalizados (GAM) con el paquete gam, para combinar varios predictores, graficar sus efectos y probar si un término necesita ser no lineal. Cierra mostrando que el método plot de gam también sirve para modelos lm y glm con splines naturales.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** splines cúbicos, nudos (knots), continuidad de primera y segunda derivada, smoothing splines, penalización de rugosidad, grados de libertad efectivos, validación cruzada leave-one-out, modelos aditivos generalizados (GAM), función s() para términos suaves, GAM logístico y escala del logit, prueba ANOVA para no linealidad, splines naturales (ns), plot.gam sobre modelos lm

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RkSrnBBx8sg) | **Introducción a splines y carga del paquete** | Se presenta el paso de los polinomios a los splines, más flexibles, y se carga el paquete splines en R. |
| [00:31](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=31s) | **Spline cúbico con nudos fijos en 25, 40 y 60** | Se ajusta un spline cúbico sobre wage y se explica que cada tramo es un polinomio cúbico, con continuidad hasta la segunda derivada y más local que un polinomio. |
| [02:08](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=128s) | **Smoothing splines y penalización de rugosidad** | Se presentan los smoothing splines, que tienen nudos en todos los puntos y controlan la suavidad mediante un término de penalización de rugosidad. |
| [02:40](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=160s) | **smooth.spline con 16 grados de libertad** | Se ajusta smooth.spline fijando 16 df, lo que deja pasar ondulaciones posiblemente excesivas en la curva. |
| [03:11](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=191s) | **Elección del suavizado por validación cruzada** | Se deja que smooth.spline elija el parámetro de rugosidad con leave-one-out cross-validation, y se aclara que la advertencia por empates en x no es un problema. |
| [04:12](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=252s) | **Grados de libertad efectivos frente al spline de nudos** | Se explica que los grados efectivos no son enteros (6.79 aquí) y se comparan con el spline de nudos fijos, que tiene seis parámetros. |
| [05:14](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=314s) | **Motivación de los modelos aditivos generalizados** | Se plantea la necesidad de mezclar varios predictores en un solo modelo y de producir gráficos claros, para lo que se usa el paquete gam. |
| [05:47](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=347s) | **Ajuste de un GAM con age, year y education** | Se ajusta gam sobre wage con términos suaves s() de 4 df para age y year, y education como factor con efectos lineales. |
| [07:20](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=440s) | **Lectura de los gráficos de efectos parciales** | Se interpretan las curvas: el salario sube con year con un bajón hacia 2005, aumenta monótonamente con education, y el gráfico no muestra todas las etiquetas del factor. |
| [08:23](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=503s) | **GAM logístico para la variable binaria de wage** | Se ajusta un GAM con respuesta binaria y se grafican las contribuciones de age, year y education a la probabilidad en escala logit, sin errores estándar. |
| [09:23](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=563s) | **Prueba ANOVA para descartar no linealidad en year** | Se compara un modelo con year lineal contra otro con término suave usando anova, y el p-valor de 0.82 indica que alcanza un término lineal. |
| [09:54](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=594s) | **El método plot de gam también sirve para lm y glm** | Se anuncia que el método de graficado de gam puede usarse con modelos ajustados por lm y glm, no solo con objetos gam. |
| [10:25](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=625s) | **Modelo lm con splines naturales ns()** | Se ajusta un lm con ns() para age y year, definiendo los splines por grados de libertad en lugar de nudos, y education como lineal. |
| [10:56](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=656s) | **Graficar un lm con plot.gam** | Como lm no es de clase gam, se invoca plot.gam explícitamente para dibujar las funciones ajustadas con sus errores estándar. |
| [11:26](https://www.youtube.com/watch?v=RkSrnBBx8sg&t=686s) | **Cierre y referencias para profundizar en GAM** | Se recomienda revisar la ayuda de gam, el libro de 1991 de Hastie y Tibshirani sobre modelos aditivos generalizados y el capítulo de ISL sobre el tema. |

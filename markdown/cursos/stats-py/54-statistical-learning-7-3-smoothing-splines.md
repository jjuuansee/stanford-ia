# Statistical Learning: 7.3 Smoothing Splines

**STATS-PY — Statistical Learning with Python** · Clase 54 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=b_HSFOnrGLI)

## Resumen

El video explica los smoothing splines, una forma de ajustar splines sin tener que elegir nudos: se minimiza el error cuadrático más una penalidad de rugosidad controlada por lambda. Se muestra que la solución es un spline cúbico con un nudo en cada valor único de x, que el ajuste es un suavizador lineal con grados de libertad efectivos, y cómo elegir lambda con validación cruzada leave-one-out, usando smooth.spline en R.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** smoothing spline, penalidad de rugosidad (roughness penalty), parámetro de suavizado lambda, segunda derivada e integral de no linealidad, spline cúbico con nudo en cada x único, suavizador lineal y matriz S, grados de libertad efectivos (traza de S), validación cruzada leave-one-out, fórmula de CV con elementos diagonales de S, smooth.spline en R, interpolación vs. recta como casos límite

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=b_HSFOnrGLI) | **Introducción: smoothing splines sin elegir nudos** | Se presenta la idea central: ajustar splines suavizados sin preocuparse por los nudos, con un enfoque matemáticamente más exigente. |
| [00:31](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=31s) | **Criterio: error cuadrático más penalidad de rugosidad** | Se define el criterio que combina la suma de residuos cuadrados con la integral del cuadrado de la segunda derivada, que penaliza las no linealidades de la función. |
| [02:07](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=127s) | **Efecto de lambda: de interpolación a recta** | Se analiza cómo lambda controla la ondulación: con lambda cero la función interpola todos los datos y con lambda infinito se vuelve lineal. |
| [03:08](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=188s) | **La solución: spline cúbico con nudo en cada x** | Se explica que la solución es un spline cúbico natural con un nudo en cada valor único de x, y se menciona la familia de splines de orden superior y la demostración matemática. |
| [04:45](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=285s) | **Ventajas del método y uso de smooth.spline en R** | Se destaca que hay un único lambda que elegir en lugar de muchos nudos, y que la función smooth.spline de R ajusta el modelo automáticamente. |
| [05:23](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=323s) | **Suavizador lineal: el ajuste como matriz S por y** | Se muestra que los valores ajustados son g-hat igual a S por y, donde S es una matriz n por n que depende de las x y de lambda, lo que la hace un suavizador lineal como la regresión lineal. |
| [06:26](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=386s) | **Grados de libertad efectivos como traza de S** | Se define la cantidad de grados de libertad efectivos como la suma de los elementos diagonales de S, que es mucho menor que n gracias a la penalidad. |
| [07:30](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=450s) | **Fijar grados de libertad en R: ejemplo con wage** | Se muestra cómo especificar df igual a 10 en smooth.spline para la relación entre age y wage, y cómo esto equivale a un polinomio de complejidad similar pero más suave. |
| [08:03](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=483s) | **Elegir lambda por validación cruzada leave-one-out** | Se presenta la fórmula de leave-one-out que evita reajustar el modelo n veces: se divide cada residuo por uno menos el elemento diagonal de S, y smooth.spline lo usa por defecto. |
| [09:37](https://www.youtube.com/watch?v=b_HSFOnrGLI&t=577s) | **Ejemplo: 16 df fijos vs. 6.8 df por CV** | Se comparan dos ajustes casi idénticos, uno con 16 grados de libertad fijos y otro con 6.8 elegidos por validación cruzada, y se aclara que los grados de libertad efectivos pueden no ser enteros. |

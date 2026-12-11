# Statistical Learning: 7.1 Polynomials and Step Functions

**STATS-PY — Statistical Learning with Python** · Clase 52 de 108 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=F-D3lZzYn50)

## Resumen

Rob y Trevor introducen los modelos no lineales como extensión de los lineales, con polinomios, step functions, splines y GAMs. Muestran cómo ajustar polinomios con bandas de error (incluido el caso logístico) y cómo las step functions dividen una variable en tramos con constantes, y la clase cierra con interacciones mediante variables dummy y la elección de los knots.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** regresión polinómica, bandas de error estándar puntuales, leverage, regresión logística polinómica, logit inverso para intervalos de confianza, rug plot, step functions, knots, variables dummy, interacciones con dummies, cross-validation para el grado d, extrapolación y colas del polinomio

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=F-D3lZzYn50) | **Motivación: la verdad rara vez es lineal** | Se plantea que la linealidad es una aproximación útil, pero que muchas veces hay que ir más allá de ella. |
| [01:05](https://www.youtube.com/watch?v=F-D3lZzYn50&t=65s) | **Mapa de métodos no lineales por complejidad** | Se enumeran polinomios, step functions, splines, regresión local y GAMs, y se anticipa que se verán con una variable y luego con varias. |
| [02:07](https://www.youtube.com/watch?v=F-D3lZzYn50&t=127s) | **Regresión polinómica y bandas de error sobre wage** | Se ajusta un polinomio a la edad sobre los datos de wage, que es lineal en los coeficientes aunque no lo sea en x. |
| [03:13](https://www.youtube.com/watch?v=F-D3lZzYn50&t=193s) | **Leverage y la cola del polinomio en los extremos** | Las bandas se ensanchan en los bordes por el leverage de pocos datos y por la flexibilidad del polinomio, lo que se describe como wagging the tail of the dog. |
| [03:45](https://www.youtube.com/watch?v=F-D3lZzYn50&t=225s) | **Regresión logística polinómica y rug plot** | Se modela la probabilidad de wage mayor a 250k, se discute la escala vertical del gráfico y se usa el rug plot para mostrar la distribución de ceros y unos. |
| [05:20](https://www.youtube.com/watch?v=F-D3lZzYn50&t=320s) | **Varianza puntual de la función ajustada** | El polinomio se trata como regresión lineal múltiple con variables derivadas, y el error estándar en x0 sale de la matriz de covarianza de los coeficientes. |
| [06:58](https://www.youtube.com/watch?v=F-D3lZzYn50&t=418s) | **Elección del grado d por cross-validation** | El grado se fija en un valor chico como 2, 3 o 4, o se elige por cross-validation como parámetro de ajuste. |
| [07:28](https://www.youtube.com/watch?v=F-D3lZzYn50&t=448s) | **Intervalos de confianza en logística vía logit inverso** | Para no salirse de [0,1], se calculan los intervalos sobre el logit ajustado y luego se transforman con el logit inverso. |
| [08:30](https://www.youtube.com/watch?v=F-D3lZzYn50&t=510s) | **Polinomios con varias variables** | Se generan transformaciones de cada variable, se apilan en una matriz grande y se ajusta un modelo lineal, anticipando que los GAMs lo hacen de forma más simple. |
| [09:03](https://www.youtube.com/watch?v=F-D3lZzYn50&t=543s) | **Limitaciones de los polinomios: colas y extrapolación** | Los polinomios tienen un comportamiento de colas muy malo, por lo que no conviene confiar en predicciones fuera o cerca de los bordes de los datos. |
| [09:34](https://www.youtube.com/watch?v=F-D3lZzYn50&t=574s) | **Ajuste de polinomios en R con poly()** | Se muestra la fórmula de modelo y la función poly() que genera las transformaciones, y se anticipa su uso en el lab. |
| [10:05](https://www.youtube.com/watch?v=F-D3lZzYn50&t=605s) | **Step functions: tramos con constantes por intervalo** | La variable continua se corta en subrangos, como edad 35, 50 y 65, y se ajusta una constante en cada tramo, lo que da una función constante por partes útil para resúmenes. |
| [11:38](https://www.youtube.com/watch?v=F-D3lZzYn50&t=698s) | **Step functions son locales; polinomios no** | Un punto afecta solo a su tramo en una step function, mientras que en un polinomio cualquier cambio puede modificar el ajuste en todo el rango. |
| [12:44](https://www.youtube.com/watch?v=F-D3lZzYn50&t=764s) | **Interacciones con variables dummy** | Se crea una dummy de año (antes o después de 2005) y se multiplica por la edad para obtener un modelo lineal distinto en cada grupo. |
| [13:46](https://www.youtube.com/watch?v=F-D3lZzYn50&t=826s) | **Dummies en R con I() y cut()** | Se explica cómo generar indicadores con la función I() para una condición y cómo cortar una variable en varios tramos con cut(), indicando los puntos de borde. |
| [14:17](https://www.youtube.com/watch?v=F-D3lZzYn50&t=857s) | **Elección de knots y alternativas suaves** | Elegir mal los puntos de corte puede ocultar la no linealidad, por lo que las funciones por tramos sirven sobre todo cuando hay cortes naturales, y se anticipan splines. |

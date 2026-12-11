# Statistical Learning: 7.Py Splines

**STATS-PY — Statistical Learning with Python** · Clase 57 de 108 · 3 min · [Ver en YouTube](https://www.youtube.com/watch?v=C9h-o6AfNX0)

## Resumen

La clase introduce los splines como funciones suaves por tramos, alternativa flexible a los polinomios de alto grado en regresión. Muestra cómo usar B-splines con el transformer de la librería ISLP y explica los natural splines, que extrapolan linealmente más allá del último knot.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** splines, funciones polinómicas por tramos, B-splines, natural splines, knots, grados de libertad, transformer de scikit-learn, extrapolación lineal, polinomios de alto grado, ISLP

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=C9h-o6AfNX0) | **Splines como funciones suaves por tramos** | Se introduce la idea de splines como funciones polinómicas por tramos, de orden cero a cúbico, siendo el cúbico el default para modelar funciones suaves. |
| [00:31](https://www.youtube.com/watch?v=C9h-o6AfNX0&t=31s) | **B-splines con el transformer de ISLP** | Se presenta el objeto B-spline de la librería ISLP, un transformer de scikit-learn con interfaz fit y transform que genera la base de B-splines según los knots y la ordenada al origen. |
| [01:04](https://www.youtube.com/watch?v=C9h-o6AfNX0&t=64s) | **Ajuste de regresión con B-splines** | Se ajusta un modelo de regresión usando la función auxiliar de splines, y se explica que los coeficientes individuales de una B-spline dicen poco y conviene mirar el gráfico de la función. |
| [01:36](https://www.youtube.com/watch?v=C9h-o6AfNX0&t=96s) | **Natural splines y extrapolación lineal** | Los natural splines son B-splines con restricciones extra: más allá del último knot se extienden linealmente en lugar de cúbicamente. |
| [02:06](https://www.youtube.com/watch?v=C9h-o6AfNX0&t=126s) | **Grados de libertad y knots en splines** | Se explica que los grados de libertad dependen de la cantidad de knots, es decir, de los puntos donde cambian las discontinuidades de las derivadas, y que 5 grados de libertad equivalen en parámetros a un polinomio de quinto orden. |
| [02:38](https://www.youtube.com/watch?v=C9h-o6AfNX0&t=158s) | **Comparación con polinomios y extrapolación** | Se compara el ajuste del natural spline con el polinomio de cuarto orden, que es muy similar, y se destaca que el spline extrapola mejor porque los polinomios crecen muy rápido más allá del borde. |

# Statistical Learning: 7.Py Generalized Additive Models (GAMs)

**STATS-PY — Statistical Learning with Python** · Clase 58 de 108 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=hQx84r2maaE)

## Resumen

La clase pasa de regresiones con splines a los modelos aditivos generalizados (GAMs), que combinan varias features, cada una con su propia función no lineal. Se muestra cómo ajustarlos con OLS y con la librería pygam, cómo interpretarlos con partial dependence plots, y cómo extenderlos a regresión logística para una variable binaria.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** GAM (modelo aditivo generalizado), Splines naturales, Grados de libertad, Penalización de suavizado (lambda), Partial dependence plot, Variables categóricas (dummies), OLS (mínimos cuadrados ordinarios), LinearGAM de pygam, LogisticGAM, Efecto lineal vs. spline, Categorías sin datos suficientes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=hQx84r2maaE) | **De splines a modelos con varias features** | Se repasa la regresión con splines y polinomios y se anuncia el paso a GAMs, donde interesa incluir más de una feature. |
| [00:32](https://www.youtube.com/watch?v=hQx84r2maaE&t=32s) | **Splines naturales para age y year con OLS** | Se ajusta un modelo con splines naturales para age y year, más education como variable categórica, usando mínimos cuadrados ordinarios. |
| [01:34](https://www.youtube.com/watch?v=hQx84r2maaE&t=94s) | **Efectos individuales con partial dependence plots** | Se explica que cada feature de un modelo aditivo tiene una función ajustada, que se visualiza con partial dependence plots, a diferencia del coeficiente único de la regresión lineal. |
| [03:09](https://www.youtube.com/watch?v=hQx84r2maaE&t=189s) | **GAM con penalización en pygam** | Se diferencia el ajuste OLS del GAM real, que usa penalización de suavizado, y se muestra cómo especificar splines por índice de columna con LinearGAM de pygam. |
| [04:42](https://www.youtube.com/watch?v=hQx84r2maaE&t=282s) | **Ajustar lambda para 5 grados de libertad** | Se modifica el parámetro lambda para obtener aproximadamente 5 grados de libertad en age y year, lo que produce curvas más suaves. |
| [05:44](https://www.youtube.com/watch?v=hQx84r2maaE&t=344s) | **Efectos de variables categóricas y logistic GAM** | Se muestra cómo se representa una variable categórica como un coeficiente por categoría y se introduce LogisticGAM para clasificación binaria, usando un efecto lineal para year. |
| [06:44](https://www.youtube.com/watch?v=hQx84r2maaE&t=404s) | **Problema de categorías con pocos casos** | Se observan estimaciones muy variables para la categoría sin diploma de secundaria en la clase de altos ingresos, porque casi no hay observaciones. |
| [07:18](https://www.youtube.com/watch?v=hQx84r2maaE&t=438s) | **Refit sin categorías vacías y cierre** | Se reajusta el modelo excluyendo las observaciones de esa categoría, se revisan los partial dependence plots de year y age, y se cierra con un comentario sobre la forma de la curva. |

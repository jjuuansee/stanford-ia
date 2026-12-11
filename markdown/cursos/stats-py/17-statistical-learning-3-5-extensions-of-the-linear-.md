# Statistical Learning: 3.5 Extensions of the Linear Model

**STATS-PY — Statistical Learning with Python** · Clase 17 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=dEBQmiXv9fk)

## Resumen

El video extiende el modelo lineal con interacciones entre variables (el efecto sinergia entre medios publicitarios), con variables cualitativas y con efectos no lineales mediante polinomios. También repasa temas omitidos del capítulo y anticipa los métodos de clasificación, árboles y regularización que siguen en el curso.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Interacción (efecto sinergia), Término de producto, Efecto principal, Principio de jerarquía, Variable dummy, Pendiente e intercepto por grupo, R², p-value, Regresión polinomial, Modelo lineal en los coeficientes, Colinealidad, Ridge y lasso

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dEBQmiXv9fk) | **Efecto sinergia y limitaciones del modelo aditivo** | Explica que el modelo lineal asume efectos independientes entre medios publicitarios y presenta el efecto sinergia (interacción) con su superficie de regresión. |
| [02:04](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=124s) | **Términos de producto para modelar interacciones** | Muestra cómo incorporar una interacción como término de producto y reinterpreta el coeficiente de TV como función de radio. |
| [03:12](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=192s) | **Significancia y R² con la interacción** | Evalúa la significancia de la interacción con su p-value bajo y el aumento de R² de 89,7% a 96,8%. |
| [04:14](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=254s) | **Interpretación de coeficientes con interacción** | Interpreta los efectos de TV y radio como funciones de la otra variable cuando hay interacción. |
| [05:18](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=318s) | **Principio de jerarquía de efectos principales** | Define el principio de jerarquía: incluir siempre los efectos principales cuando se incluye una interacción, aunque su p-value no sea significativo. |
| [06:25](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=385s) | **Interacción entre variable cualitativa y cuantitativa** | Modela la interacción entre estudiante (cualitativa) e ingreso (cuantitativa) con variables dummy, obteniendo interceptos y pendientes distintos por grupo. |
| [09:03](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=543s) | **Motivación de efectos no lineales con polinomios** | Introduce las no linealidades comparando un ajuste lineal con polinomios de grado 2 y 5 sobre mpg y horsepower. |
| [10:35](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=635s) | **Polinomios como variables adicionales en regresión** | Muestra cómo agregar horsepower² como variable nueva y por qué el modelo sigue siendo lineal en los coeficientes. |
| [11:36](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=696s) | **Temas no cubiertos: outliers, leverage y colinealidad** | Repasa temas omitidos del capítulo: outliers, varianza no constante de los errores, puntos de alto leverage y colinealidad. |
| [12:09](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=729s) | **Transición a clasificación y no linealidades** | Anticipa la regresión logística, las SVM y técnicas no lineales como kernel smoothing, splines y modelos aditivos generalizados. |
| [13:15](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=795s) | **Árboles, bagging, random forests y boosting** | Adelanta los métodos basados en árboles y sus extensiones (bagging, random forests y boosting) para capturar no linealidades e interacciones. |
| [13:48](https://www.youtube.com/watch?v=dEBQmiXv9fk&t=828s) | **Regularización: ridge regression y lasso** | Anticipa la regularización con ridge regression y lasso para datasets con muchísimas variables. |

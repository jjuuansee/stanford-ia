# Lecture 3: Weighted Least Squares

**CS229 — Machine Learning (Primavera 2026)** · Clase 3 de 17 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=uJF_gL3jhxI)

## Resumen

Clase de CS229 que justifica least squares desde un modelo probabilístico con ruido Gaussiano IID y presenta el principio de maximum likelihood. Con ese marco se deriva logistic regression para clasificación binaria, y se cierra con el método de Newton comparado con SGD en costo y uso práctico.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** maximum likelihood, probabilistic interpretation, ruido Gaussiano IID, log-likelihood, least squares, logistic regression, sigmoid / link function, clasificación binaria, gradient ascent/descent, método de Newton, Hessian, SGD vs Newton

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=uJF_gL3jhxI) | **Agenda: clasificación y maximum likelihood** | Se presenta el plan de la clase: interpretación probabilística de regresión lineal, logistic regression y Newton's method, todo bajo el marco de maximum likelihood. |
| [03:00](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=180s) | **Repaso de least squares y modelo con ruido** | Se retoma el objetivo de least squares y se asume que los datos se generan como y = theta·x + epsilon, con epsilon como ruido que abstrae lo que no se modela. |
| [07:25](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=445s) | **Supuestos sobre el ruido: media cero e IID** | Se asume que los errores tienen media cero, son independientes e idénticamente distribuidos y con varianza sigma cuadrado, lo que lleva a Gaussianas. |
| [13:42](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=822s) | **La distribución Gaussiana y sus partes** | Se repasa la notación normal, la densidad y el rol de la varianza, con preguntas sobre distribuciones asimétricas y multimodales. |
| [19:00](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=1140s) | **Distribución de y condicionada a x y theta** | Se deduce que y dado x es normal con media theta·x y varianza sigma cuadrado, y se distingue condicionar de parametrizar. |
| [24:00](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=1440s) | **Likelihood y log-likelihood** | Por independencia la likelihood es un producto sobre los datos; al tomar logs se obtiene una suma numéricamente estable. |
| [28:00](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=1680s) | **Maximum likelihood equivale a least squares** | Se muestra que maximizar la log-likelihood Gaussiana es minimizar la loss de least squares, y se discute de dónde sale sigma cuadrado. |
| [34:30](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=2070s) | **Por qué least squares falla para clasificación** | Con labels 0/1, el ajuste por least squares se ve afectado por puntos lejanos y produce predicciones fuera de rango. |
| [38:00](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=2280s) | **Link function sigmoide y logistic regression** | Se introduce una link function monótona y suave (sigmoide) para interpretar la salida como probabilidad de pertenecer a la clase. |
| [41:30](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=2490s) | **Maximum likelihood para logistic regression** | Se arma la likelihood binaria, se toman logs y se resuelve con gradient ascent/SGD, obteniendo la forma error por x. |
| [46:30](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=2790s) | **Resumen de la receta y puente a la próxima clase** | Se resume el patrón modelar la probabilidad, pasar a logs y correr gradient descent, que se extenderá a GLMs. |
| [47:55](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=2875s) | **Método de Newton** | Se deriva Newton's method con la aproximación lineal de Taylor, su versión multidimensional con Hessian y pseudo inversa. |
| [55:20](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=3320s) | **Costo de Newton vs SGD y su uso real** | Se compara el costo por paso de SGD, minibatch, gradient descent y Newton, y se discute dónde se usa Newton, L-BFGS y AdaGrad/Adam. |
| [1:01:30](https://www.youtube.com/watch?v=uJF_gL3jhxI&t=3690s) | **Cierre y adelanto de GLMs** | Se resume lo visto y se anticipa que la próxima clase trata generalized linear models, retomando el tema multi-clase. |

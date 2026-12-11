# Statistical Learning: 7.2 Piecewise Polynomials and Splines

**STATS-PY — Statistical Learning with Python** · Clase 53 de 108 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=FrVaxvwCLYM)

## Resumen

Clase de STATS-PY (Statistical Learning, 7.2) sobre piecewise polynomials y splines. Explica cómo pasar de polinomios globales y constantes por tramos a polinomios por tramos con restricciones de continuidad, y define los cubic splines y los natural cubic splines. Cierra con la representación mediante funciones base truncadas, la elección de knots y los grados de libertad.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** piecewise polynomials, knots, cubic spline, linear spline, continuidad de derivadas, funciones base truncadas (truncated power basis), natural cubic spline, extrapolación lineal en los bordes, grados de libertad, ubicación de knots por cuantiles, polinomios globales vs. locales, bs() y ns() en R

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FrVaxvwCLYM) | **De polinomios globales a por tramos** | Se presenta la idea de usar polinomios distintos en cada región en lugar de constantes, con un ejemplo de dos regiones y un knot en 50. |
| [00:33](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=33s) | **Continuidad y suavidad en los knots** | Se muestra que un ajuste por tramos sin restricciones tiene un quiebre feo, y que forzar continuidad y derivadas mejora la forma del ajuste hasta llegar al cubic spline. |
| [02:12](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=132s) | **Splines lineales y grado de continuidad** | Se define el linear spline y se explica que el orden de continuidad es uno menos que el grado del polinomio. |
| [03:13](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=193s) | **Compromiso entre localidad y suavidad** | Se compara la progresión global → constantes por tramos → splines, buscando algo a la vez local y suave. |
| [03:44](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=224s) | **Linear splines con funciones base truncadas** | Se representa el linear spline como expansión en base con x y las funciones (x − ξk)+, que permiten cambiar la pendiente en cada knot. |
| [06:23](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=383s) | **Cubic splines con base truncada cúbica** | Se define el cubic spline como polinomio cúbico por tramos con derivadas continuas hasta orden 2, y se muestra su base con x², x³ y potencias truncadas de grado 3. |
| [08:02](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=482s) | **Natural cubic spline y extrapolación lineal** | Se explica que el natural cubic spline agrega restricciones de linealidad en los bordes, lo que libera cuatro parámetros y da mejor comportamiento en las colas. |
| [10:06](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=606s) | **Splines en R: bs(), ns() y ejemplo** | Se muestra cómo ajustar splines en R con bs() y ns() (paquete splines), con un ejemplo de función de edad y regresión logística. |
| [10:37](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=637s) | **Ubicación de knots y grados de libertad** | Se propone ubicar los knots en cuantiles de x y se explica que un cubic spline con K knots tiene K+4 grados de libertad, mientras que el natural spline tiene K. |
| [12:10](https://www.youtube.com/watch?v=FrVaxvwCLYM&t=730s) | **Splines vs. polinomios de grado alto** | Se compara un polinomio de grado 14 con un natural cubic spline de 14 knots, y se concluye que los splines son más estables y locales. |

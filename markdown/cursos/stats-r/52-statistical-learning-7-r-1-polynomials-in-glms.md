# Statistical Learning: 7.R.1 Polynomials in GLMs

**STATS-R — Statistical Learning with R** · Clase 52 de 104 · 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=ywQviM69DKI)

## Resumen

El video es una clase de R de STATS-R sobre cómo ajustar funciones no lineales con polinomios: se usa poly() en lm, se grafican la función ajustada y las bandas de error estándar, y se comparan modelos anidados con anova. También se extiende el enfoque a regresión logística con GLM y se anticipan los splines con el paquete gam.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Regresión polinómica, poly() y polinomios ortogonales, Fórmulas en R (I() y el operador ^), Bandas de error estándar (±2 SE), Predicción con predict() en R, Modelos anidados y anova(), Regresión logística con GLM (family = binomial), Transformación inversa logit, Intervalos de confianza en escala logit, Jitter para visualizar densidad de datos, R Markdown con LaTeX

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ywQviM69DKI) | **Introducción y configuración en R Markdown** | Se presenta la sesión en R Markdown, se carga la librería ISLR y el data frame wage. |
| [01:37](https://www.youtube.com/watch?v=ywQviM69DKI&t=97s) | **Regresión polinómica con poly() y lm** | Se ajusta wage contra age con un polinomio de grado 4 usando poly() dentro de la fórmula de lm y se interpretan los coeficientes ortogonales. |
| [03:11](https://www.youtube.com/watch?v=ywQviM69DKI&t=191s) | **Polinomios ortogonales y coeficientes correlacionados** | Se explica por qué poly() genera bases ortogonales, lo que permite evaluar los coeficientes por separado. |
| [03:42](https://www.youtube.com/watch?v=ywQviM69DKI&t=222s) | **Graficar la función ajustada con bandas de error** | Se construye una grilla de edades, se predicen valores con standard errors y se dibujan la curva y las bandas de ±2 SE. |
| [07:23](https://www.youtube.com/watch?v=ywQviM69DKI&t=443s) | **Ajuste directo de polinomios con I()** | Se ajusta el mismo polinomio escribiendo age, age^2, age^3 y age^4 con I(), y se verifica que la curva ajustada es idéntica aunque cambien los coeficientes y p-valores. |
| [10:00](https://www.youtube.com/watch?v=ywQviM69DKI&t=600s) | **Comparación de modelos anidados con anova** | Se comparan secuencias de modelos anidados con education y polinomios de distintos grados en age usando anova, que es el método general para decidir la complejidad. |
| [12:08](https://www.youtube.com/watch?v=ywQviM69DKI&t=728s) | **Regresión logística polinómica con GLM** | Se crea una respuesta binaria (wage > 250), se ajusta un GLM binomial con polinomio de grado 3 y se nota que la ortogonalidad se pierde en GLM. |
| [14:44](https://www.youtube.com/watch?v=ywQviM69DKI&t=884s) | **Bandas de error en escala logit y transformación** | Se calculan bandas de error sobre el predictor lineal con cbind y se transforman a probabilidad con la inversa de logit, de modo que las bandas queden dentro de [0,1]. |
| [19:30](https://www.youtube.com/watch?v=ywQviM69DKI&t=1170s) | **Visualización de probabilidades con datos y jitter** | Se grafica la probabilidad ajustada con su intervalo de confianza junto a los datos, usando jitter para mostrar la densidad de observaciones. |
| [20:34](https://www.youtube.com/watch?v=ywQviM69DKI&t=1234s) | **Resumen y anticipo de splines con gam** | Se resumen los temas vistos (polinomios, comparación, gráficos y GLM) y se anuncia que la próxima sección tratará splines con el paquete gam. |

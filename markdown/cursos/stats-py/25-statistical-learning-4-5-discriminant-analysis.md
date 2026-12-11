# Statistical Learning: 4.5 Discriminant Analysis

**STATS-PY — Statistical Learning with Python** · Clase 25 de 108 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=oJc2r246VoQ)

## Resumen

La clase introduce el análisis discriminante, un método de clasificación que modela la distribución de X en cada clase por separado y usa el teorema de Bayes para obtener la probabilidad de Y dado X. Se explican LDA y QDA con distribuciones gaussianas, cómo los priors y las densidades determinan la frontera de decisión, y por qué este método puede ser más estable que la regresión logística en ciertos casos.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Análisis discriminante, Teorema de Bayes, Prior (π_k), Densidad por clase f_k(x), LDA (linear discriminant analysis), QDA (quadratic discriminant analysis), Distribución gaussiana, Frontera de decisión, Regresión logística, Separación perfecta de clases, Clasificador de Bayes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=oJc2r246VoQ) | **Enfoque generativo del análisis discriminante** | Se presenta el análisis discriminante como un enfoque distinto que modela la distribución de X en cada clase y usa Bayes para obtener P(Y\|X). |
| [00:32](https://www.youtube.com/watch?v=oJc2r246VoQ&t=32s) | **LDA y QDA con distribuciones gaussianas** | Se explica que asumir densidades normales por clase lleva a LDA o QDA, y que el enfoque también admite otras distribuciones. |
| [01:05](https://www.youtube.com/watch?v=oJc2r246VoQ&t=65s) | **Teorema de Bayes aplicado a clasificación** | Se desarrolla la fórmula de Bayes con priors, densidades por clase y la marginal de X, usando la notación π_k y f_k(x). |
| [03:10](https://www.youtube.com/watch?v=oJc2r246VoQ&t=190s) | **Frontera de decisión con priors iguales** | Se grafica π_k·f_k(x) para dos clases con igual prior y se muestra que la frontera cae donde las densidades se cruzan. |
| [04:45](https://www.youtube.com/watch?v=oJc2r246VoQ&t=285s) | **Efecto de priors desiguales en la frontera** | Con priors 0.3 y 0.7 la clase más probable se expande y la frontera se desplaza hacia la clase menos frecuente. |
| [05:49](https://www.youtube.com/watch?v=oJc2r246VoQ&t=349s) | **Motivos para usar discriminante frente a logística** | Se mencionan la inestabilidad de la regresión logística con clases bien separadas, la estabilidad con n pequeño y las vistas de baja dimensión con más de dos clases. |
| [06:52](https://www.youtube.com/watch?v=oJc2r246VoQ&t=412s) | **Bayes como clasificador óptimo y cierre** | Si el supuesto normal es correcto, la regla de Bayes es la mejor clasificación posible, y se cierra el tema con un comentario sobre ese punto. |

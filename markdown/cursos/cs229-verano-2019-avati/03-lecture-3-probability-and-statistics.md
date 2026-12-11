# Lecture 3 - Probability and Statistics

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 3 de 23 · 1 h 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=Mi8wnYc1m04)

## Resumen

Esta clase de CS229 cierra el repaso de probabilidad (variables aleatorias, esperanza, varianza, distribuciones conjuntas, independencia, Bayes y la Gaussiana multivariada) y explica por qué la estadística es la base del machine learning. Termina con la estimación por máxima verosimilitud (MLE), derivada para la Gaussiana, y presenta el planteo de la regresión lineal como problema de aprendizaje supervisado.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** espacio muestral y eventos, variable aleatoria, función de distribución acumulada (CDF), PMF y PDF, esperanza y Monte Carlo, varianza y mediana, distribución conjunta y marginal, regla de Bayes y regla de la cadena, covarianza, Gaussiana multivariada, esperanza condicional, máxima verosimilitud (MLE)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Mi8wnYc1m04) | **Repaso de la clase anterior y plan de hoy** | Se recuerdan determinante, descomposiciones de matrices y cálculo matricial, y se anuncia que hoy se termina probabilidad, se introduce estadística y se empieza con regresión lineal. |
| [01:41](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=101s) | **Espacio muestral, eventos e independencia** | Se definen espacio muestral, eventos como subconjuntos y los axiomas de probabilidad, junto con la independencia entre eventos. |
| [02:43](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=163s) | **Variables aleatorias y función de distribución acumulada** | Una variable aleatoria mapea resultados a la recta real y su CDF asigna probabilidad a los valores menores o iguales a un umbral. |
| [06:20](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=380s) | **PMF, PDF y probabilidad en variables continuas** | Se distingue la función de masa para discretas y la densidad para continuas, y se explica por qué la probabilidad de un valor puntual es cero en el caso continuo. |
| [10:48](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=648s) | **Esperanza y estimación Monte Carlo** | Se define la esperanza de g(X) como promedio ponderado, y se muestra que el promedio de muestras converge a ella según la ley de los grandes números. |
| [17:41](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=1061s) | **Varianza, mediana y parámetros de distribuciones** | La varianza mide la dispersión alrededor de la media, la mediana divide la masa en partes iguales y los parámetros resumen la forma de una distribución. |
| [23:01](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=1381s) | **Distribuciones conjuntas, marginales y regla de la cadena** | Se presentan la CDF y PMF/PDF conjuntas, la marginalización por suma o integración y la regla de la cadena que descompone la conjunta en marginal por condicional. |
| [31:05](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=1865s) | **Independencia de variables y covarianza** | Dos variables son independientes si la conjunta es el producto de las marginales, y la covarianza mide su relación lineal, con Cov(X,X) igual a Var(X). |
| [36:34](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=2194s) | **Densidad de la Gaussiana multivariada** | Se analiza la fórmula de la densidad normal multivariada, con media, matriz de covarianza semidefinida positiva, forma cuadrática y constante de normalización. |
| [42:23](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=2543s) | **Intuición de media y covarianza en la Gaussiana** | Con ejemplos en dos dimensiones se ve cómo la media desplaza la distribución y la covarianza define la forma, la dispersión y la correlación entre variables. |
| [50:52](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=3052s) | **Esperanza condicional, ley total y Bayes** | E[X\|Y] es una variable aleatoria, la ley de esperanza total descompone E[X] condicionando en Y y se presenta la regla de Bayes condicional. |
| [1:01:46](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=3706s) | **Estadística versus machine learning** | La probabilidad parte de los parámetros para predecir datos, la estadística parte de los datos para inferir parámetros, y el machine learning usa esas herramientas para predecir datos futuros. |
| [1:08:18](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=4098s) | **Máxima verosimilitud y supuesto IID** | Se plantea la estimación por MLE con datos Gaussianos y el supuesto de muestras independientes e idénticamente distribuidas, que permite factorizar la densidad conjunta. |
| [1:18:34](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=4714s) | **Verosimilitud versus densidad de probabilidad** | La misma expresión se interpreta como densidad en función de los datos o como verosimilitud en función de los parámetros, y la verosimilitud no necesariamente integra a uno. |
| [1:24:45](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=5085s) | **Procedimiento MLE y log-verosimilitud** | Se busca el argmax de la verosimilitud y se justifica pasar al logaritmo, que es monótono, convierte el producto en suma y no cambia el estimador. |
| [1:32:25](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=5545s) | **Derivación del estimador de media Gaussiana** | Se derivan respecto de mu la log-verosimilitud Gaussiana, usando derivadas de formas cuadráticas, hasta obtener que la media estimada es el promedio de los datos. |
| [1:43:11](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=6191s) | **Derivación del estimador de covarianza Gaussiana** | Mediante el cambio de variable S igual a la inversa de Sigma y derivadas de log-determinante, se obtiene que la covarianza estimada es el promedio de los productos de desvíos respecto de la media. |
| [1:49:45](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=6585s) | **Aprendizaje supervisado y planteo de regresión lineal** | Se introduce el aprendizaje supervisado con pares (x, y), la función hipótesis h_theta que el algoritmo aprende y predice sobre nuevos datos, como preámbulo de la regresión lineal de la próxima clase. |

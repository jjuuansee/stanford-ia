# Lecture 2 - Matrix Calculus and Probability Theory

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 2 de 23 · 1 h 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=b0HvwszmqcQ)

## Resumen

La clase 2 de CS229 (Stanford, verano 2019) cierra el repaso de álgebra lineal y arranca el de cálculo matricial y teoría de probabilidad, que son los prerequisitos antes de empezar con machine learning. Se ven eigenvalores, determinantes, formas cuadráticas, descomposiciones SVD y eigendescomposición, gradientes y Hessianos, y los conceptos básicos de variables aleatorias, esperanza y estimación Monte Carlo.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Proyección sobre un subespacio y matriz de proyección, Eigenvalores y eigenvectores, Determinante como factor de cambio de volumen, Espectro de una matriz y teorema espectral, Forma cuadrática y definitividad (PSD, PD), Descomposición SVD, Eigendescomposición, Gradiente, Jacobiano y Hessiano, Convexidad y puntos silla, Espacio muestral, eventos y axiomas de probabilidad, Variable aleatoria, CDF y PDF, Valor esperado y estimación Monte Carlo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=b0HvwszmqcQ) | **Plan de la clase y repaso de operaciones matriciales** | Se presenta el plan de la clase y se repasan vectores, productos interno y externo, producto matriz-vector y matriz-matriz, interpretando las matrices como funciones. |
| [04:07](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=247s) | **Proyecciones sobre subespacios y matriz de proyección** | Se explica qué es proyectar un vector sobre el subespacio generado por las columnas de X, con la fórmula de la matriz de proyección y una discusión sobre proyecciones separadas. |
| [11:15](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=675s) | **Eigenvalores, transformaciones y elipsoides** | Se introducen los eigenvectores como direcciones que solo se reescalan y se visualiza cómo una matriz simétrica transforma una esfera unitaria en un elipsoide. |
| [19:55](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=1195s) | **Determinante, volumen y espectro de una matriz** | Se muestra que el determinante es el producto de los eigenvalores y el factor de cambio de volumen, y se define el espectro como el conjunto de eigenvalores. |
| [23:09](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=1389s) | **Formas cuadráticas y definitividad de matrices** | Se define x^T A x, se explica por qué se asume simetría y se clasifican las matrices como positiva/negativa definida, semidefinida o indefinida, relacionándolo con el signo de los eigenvalores. |
| [36:41](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=2201s) | **Descomposiciones SVD y eigendescomposición** | Se comparan la SVD (válida para cualquier matriz) y la eigendescomposición (solo matrices cuadradas), interpretando cada una como una secuencia de rotaciones y escalados, y cuándo coinciden. |
| [1:02:50](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=3770s) | **Gradientes, Jacobianos y Hessianos** | Se distinguen funciones escalares y vectoriales de entrada vectorial, se definen gradiente, Jacobiano y Hessiano, y se menciona su uso en redes neuronales. |
| [1:10:30](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=4230s) | **Convexidad y puntos silla según el Hessiano** | Se explica que un Hessiano semidefinido positivo implica una función convexa con mínimo global único, mientras que uno indefinido indica puntos silla y optimización más difícil. |
| [1:12:35](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=4355s) | **Cálculo de gradientes con ejemplos básicos** | Se calculan gradientes de b^T x, x^T A x y del log-determinante, aplicando la definición por derivadas parciales y la regla del producto. |
| [1:30:18](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=5418s) | **Espacio muestral, eventos y axiomas de probabilidad** | Se repasan los conceptos de espacio muestral, eventos como subconjuntos, los tres axiomas, probabilidad condicional e independencia. |
| [1:37:37](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=5857s) | **Variables aleatorias, CDF, PMF y PDF** | Se define la variable aleatoria como una función de outcomes a reales y se presentan la función de distribución acumulada, la masa de probabilidad y la densidad. |
| [1:47:14](https://www.youtube.com/watch?v=b0HvwszmqcQ&t=6434s) | **Valor esperado, ley de los grandes números y Monte Carlo** | Se define la esperanza de g(X) como promedio ponderado o integral, y se explica que el promedio muestral converge a ella por la ley de los grandes números, lo que da el estimador Monte Carlo. |

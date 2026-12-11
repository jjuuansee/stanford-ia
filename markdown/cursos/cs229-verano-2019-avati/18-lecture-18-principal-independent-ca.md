# Lecture 18 - Principal & Independent CA

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 18 de 23 · 1 h 53 min · [Ver en YouTube](https://www.youtube.com/watch?v=7pJ6XNvpO8M)

## Resumen

La clase cierra el tratamiento de factor analysis, repasando su modelo latente lineal y su algoritmo EM, y luego presenta PCA como búsqueda de un subespacio de máxima varianza resuelto con autovectores y SVD. Termina con ICA, que separa señales mezcladas (el problema del cocktail party) apoyándose en independencia y no gaussianidad de las fuentes.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** EM (expectation-maximization), Factor analysis, Variables latentes, Matriz singular y ruido diagonal, PCA, Estandarización de columnas, Maximización de varianza proyectada, Autovectores y autovalores, Varianza retenida, SVD, Power iteration, ICA y matriz de desmezcla, Supuesto de no gaussianidad, Jacobiano

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7pJ6XNvpO8M) | **Plan de la clase y repaso de EM** | Se anuncia que se cierra factor analysis y se ve PCA e ICA, y se repasa la prueba de que EM aumenta la verosimilitud en cada iteración usando la cota ELBO y la desigualdad de Jensen. |
| [04:21](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=261s) | **Modelo de factor analysis y analogía con regresión** | Se define el modelo con latentes z de baja dimensión, la matriz L, la media mu y el ruido psi, y se interpreta como d regresiones lineales en paralelo. |
| [11:31](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=691s) | **Paso E y paso M de factor analysis** | En el paso E se calcula la posterior gaussiana de z dado x, y en el paso M se reestiman L, mu y psi, con mu igual a la media muestral. |
| [14:22](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=862s) | **Interpretación de las actualizaciones de L y psi** | Se reescriben las actualizaciones como una regresión lineal regularizada para L y como el error de reconstrucción de x para psi, con preguntas sobre las variables latentes. |
| [27:12](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=1632s) | **Cómo FA evita la matriz singular** | La covarianza marginal de x es LL transpuesta más psi, un término de rango bajo más una diagonal, que por lo tanto no es singular. |
| [28:44](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=1724s) | **Motivación de PCA: subespacios de baja dimensión** | Se presenta PCA para datos con n mayor que d, con el ejemplo de habilidad y disfrute al volar helicópteros como variables correlacionadas que viven en un espacio menor. |
| [34:38](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=2078s) | **Estandarización de las columnas** | Se centra cada columna restando su media y se divide por su desvío estándar para volverse independiente de las unidades de medida. |
| [39:31](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=2371s) | **PCA como maximización de la varianza proyectada** | Se busca el subespacio sobre el que la proyección de los puntos tiene la mayor varianza, representado por vectores unitarios u. |
| [45:01](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=2701s) | **Derivación: autovectores de la matriz de covarianza** | El problema de maximizar u transpuesta por la covarianza muestral se resuelve con el autovector de mayor autovalor, y en general con los k autovectores principales. |
| [53:39](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=3219s) | **Elegir k según la varianza retenida** | Se ordenan los autovalores de forma decreciente y se elige el menor k tal que la suma de los primeros k sobre el total alcance un porcentaje como 95%. |
| [57:52](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=3472s) | **SVD y su relación con la eigendescomposición** | Se explica que la eigendescomposición de X transpuesta por X equivale a la SVD de X, y que sus autovalores dan los valores singulares al cuadrado. |
| [1:00:27](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=3627s) | **Dos interpretaciones de PCA y tarea** | Se contrasta maximizar la varianza proyectada con minimizar el error de reconstrucción, que llevan a la misma solución, como ejercicio para la tarea. |
| [1:02:35](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=3755s) | **Taxonomía de algoritmos y diferencias entre FA y PCA** | Se clasifican k-means, GMM, FA y PCA como clustering o subespacios, probabilísticos o no, y se comparan en que FA modela el ruido, PCA permite elegir k a posteriori y las matrices recuperadas van en direcciones opuestas. |
| [1:13:07](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=4387s) | **Power iteration para autovectores de matrices grandes** | Se describe cómo obtener el autovector principal multiplicando repetidamente un vector aleatorio por la matriz y normalizando, y luego deflacionando para el siguiente. |
| [1:17:29](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=4649s) | **Problema del cocktail party y source separation** | Se plantea que d micrófonos registran combinaciones lineales de d hablantes, y el objetivo es recuperar las fuentes con la matriz de desmezcla W igual a la inversa de A. |
| [1:24:13](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=5053s) | **Supuestos de ICA: independencia y no gaussianidad** | Se enumeran los supuestos de igual número de fuentes y micrófonos, relación lineal, independencia entre fuentes y que ninguna sea gaussiana. |
| [1:29:18](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=5358s) | **Demo de separación de audio** | Se reproduce la separación de dos grabaciones mezcladas (conteo en inglés y español) a partir solo de las señales mezcladas. |
| [1:30:51](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=5451s) | **Distribuciones no gaussianas y ambigüedad de rotación** | Con gaussianas las elipses tienen ambigüedad rotacional, mientras que con Laplace y logística las formas en esquinas permiten recuperar las fuentes salvo permutación y signo. |
| [1:39:49](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=5989s) | **Cambio de variables y Jacobiano** | Se deriva que al transformar y = Wx la densidad se corrige por el valor absoluto del determinante de W, que aparece como término de log determinante. |
| [1:45:43](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=6343s) | **Verosimilitud de ICA y regla de actualización** | Se define la verosimilitud en función de W con fuentes distribuidas como logística y se obtiene la regla de gradiente estocástico para actualizar W. |
| [1:51:29](https://www.youtube.com/watch?v=7pJ6XNvpO8M&t=6689s) | **Tareas, tips y preguntas finales** | Se proponen variantes de la tarea con distribución de Laplace y cinco clips, se da la derivada del valor absoluto y se cierra con preguntas. |

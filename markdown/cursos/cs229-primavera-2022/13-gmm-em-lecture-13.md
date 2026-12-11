# GMM (EM) · Lecture 13

**CS229 — Machine Learning (Primavera 2022)** · Clase 13 de 19 · 1 h 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=khTGx7m3Y8A)

## Resumen

La clase presenta el algoritmo EM como una forma de hacer MLE en modelos con variables latentes, usando convexidad y la desigualdad de Jensen para construir una cota inferior (ELBO) que se optimiza iterativamente. Luego aplica el método a GMM, derivando los pesos posteriores (E-step) y las actualizaciones de medias, covarianzas y pesos de mezcla (M-step), incluyendo el manejo de restricciones con multiplicadores de Lagrange.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Variables latentes, Estimación por máxima verosimilitud (MLE), Convexidad y funciones cóncavas, Desigualdad de Jensen, ELBO (cota inferior de la log-verosimilitud), Algoritmo EM (paso E y paso M), Pesos posteriores w_ij, Modelo de mezcla gaussiana (GMM), Restricciones y multiplicadores de Lagrange, Monotonía y convergencia a óptimo local, Factor analysis (adelanto)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=khTGx7m3Y8A) | **Recap de k-means, GMM y variables latentes** | Se repasan k-means y GMM como primeros algoritmos no supervisados y la idea de adivinar la variable latente y luego resolver un problema tipo supervisado. |
| [02:09](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=129s) | **Motivación: pasar a MLE y hoja de ruta** | Se plantea que EM se va a derivar desde un marco de máxima verosimilitud más principiado y se adelanta que factor analysis será el siguiente ejemplo. |
| [04:09](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=249s) | **Convexidad: conjuntos y funciones convexas** | Se define convexidad de conjuntos con segmentos entre puntos y luego de funciones mediante su grafo, con ejemplos gráficos como x al cuadrado. |
| [14:20](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=860s) | **Test de convexidad con segunda derivada** | Se prueba con Taylor que una segunda derivada positiva implica convexidad y se distingue convexidad estricta de fuerte. |
| [20:02](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=1202s) | **Desigualdad de Jensen y funciones cóncavas** | Se enuncia Jensen como E[f(X)] mayor o igual que f(E[X]) para f convexa, se extiende a funciones cóncavas y se explica por qué se maximiza con ellas. |
| [25:19](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=1519s) | **Formulación de MLE con variables latentes** | Se escribe la log-verosimilitud de los datos marginalizando la variable latente z sobre P(x, z; theta). |
| [29:29](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=1769s) | **Curvas sustitutas y pasos E y M** | Se describe el procedimiento iterativo: en cada paso se construye una cota inferior tight de la función objetivo, se maximiza y se repite desde el nuevo theta. |
| [35:14](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=2114s) | **Construcción de la cota con Q y Jensen** | Se introduce una distribución Q sobre z, se reescribe el término como esperanza y se aplica Jensen para obtener una cota inferior término a término. |
| [47:20](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=2840s) | **ELBO y formalización del algoritmo EM** | Se define el ELBO, se elige Q(z) como la posterior p(z given x; theta) para que la cota sea exacta en el theta actual y se escriben los pasos E y M. |
| [54:46](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=3286s) | **Resumen de EM como MLE y convergencia** | Se aclara que la secuencia de verosimilitudes es monótona no decreciente, que no garantiza óptimo global y cómo decidir el criterio de corte. |
| [56:22](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=3382s) | **Planteo de EM para el modelo GMM** | Se retoma el modelo de mezcla gaussiana en una dimensión con clusters, medias, varianzas y probabilidades de cluster para aplicar el marco general. |
| [59:30](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=3570s) | **E-step de GMM: pesos posteriores con Bayes** | Se calcula la probabilidad de que cada punto pertenezca a cada cluster combinando verosimilitud gaussiana y peso del cluster mediante la regla de Bayes. |
| [1:05:38](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=3938s) | **M-step de GMM: objetivo fi(theta) y notación** | Se escribe explícitamente la función objetivo fi(theta) con los pesos w_ij, la densidad gaussiana con covarianza dependiente de j y el término de mezcla phi_j. |
| [1:11:47](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=4307s) | **Estimación de las medias como promedios ponderados** | Se derivan respecto de mu_j, se igualan a cero usando que la covarianza es full rank y se obtiene la media ponderada por los pesos w_ij. |
| [1:16:36](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=4596s) | **Restricción de phi y multiplicadores de Lagrange** | Se explica que los phi_j deben sumar 1, se introduce el multiplicador de Lagrange y se obtiene phi_j como promedio de los pesos w_ij. |
| [1:25:40](https://www.youtube.com/watch?v=khTGx7m3Y8A&t=5140s) | **Cierre: GMM es EM y adelanto de factor analysis** | Se resume que GMM es un caso de EM, se recomienda repasar medias ponderadas y optimización con restricciones, y se anticipa factor analysis para la próxima clase. |

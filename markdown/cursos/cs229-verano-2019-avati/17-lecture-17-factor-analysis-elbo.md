# Lecture 17 - Factor Analysis & ELBO

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 17 de 23 · 1 h 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=pA-bo8_HNy4)

## Resumen

La clase termina el algoritmo de Expectation Maximization (EM): se demuestra que converge, se aplica a Gaussian mixture models y se repasa k-means como antecedente. Luego se introduce factor analysis, un modelo de variables latentes continuas para datos de alta dimensión, y se deriva con EM el E-step y el M-step.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Expectation Maximization (EM), ELBO (evidence lower bound), Desigualdad de Jensen, Gaussian mixture model (GMM), k-means y coordinate descent, Variables latentes, Posterior p(z|x), Factor analysis, Covarianza singular en alta dimensión, Propiedad de escala y ubicación de Gaussianas, Complemento de Schur, Convergencia monótona de la log-verosimilitud

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pA-bo8_HNy4) | **Plan de la clase y recap de aprendizaje no supervisado** | Se presenta el temario (convergencia de EM, GMM y factor analysis) y se repasa que el aprendizaje no supervisado trabaja solo con x, sin etiquetas y. |
| [00:38](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=38s) | **Recap de k-means y coordinate descent** | Se explica k-means como asignación de puntos al centroide más cercano seguida de actualización de centroides, y se lo interpreta como coordinate descent sobre la función de distorsión. |
| [03:51](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=231s) | **Gaussian mixture model como soft k-means** | Se describe el modelo generativo de GMM con z multinomial y x gaussiano, y el algoritmo heurístico con pesos w_ij que funciona como versión blanda de k-means. |
| [09:11](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=551s) | **Log-verosimilitud marginal, Jensen y ELBO** | Se deriva la cota inferior ELBO a partir de log p(x) usando una distribución q arbitraria y la desigualdad de Jensen, y se muestra que es exacta cuando q es el posterior p(z\|x). |
| [12:50](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=770s) | **Forma general del algoritmo EM** | Se presentan el E-step (calcular el posterior q) y el M-step (maximizar el ELBO con q fijo) de forma iterativa, con una visualización de cotas que se ajustan en cada iteración. |
| [19:13](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=1153s) | **Preguntas: datos nuevos, posterior y softmax** | Se responde cómo asignar nuevos clientes a clusters en k-means y GMM, y se explica que el posterior de GMM toma forma de softmax, lineal o cuadrática según las covarianzas. |
| [25:51](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=1551s) | **Prueba de convergencia de EM** | Se demuestra que la log-verosimilitud no decrece en cada iteración usando Jensen y la optimalidad del M-step, por lo que la secuencia converge porque está acotada superiormente. |
| [36:27](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=2187s) | **Receta de EM aplicada a Gaussian mixture model** | Se aplica la receta (definir el modelo, identificar latentes y parámetros, E-step con Bayes, M-step) para reobtener las reglas de actualización de GMM, con preguntas sobre los múltiples μ y Σ. |
| [58:05](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=3485s) | **Motivación de factor analysis: covarianza singular** | Se muestra que con d mucho mayor que n la matriz de covarianza muestral es singular, lo que impide evaluar la densidad gaussiana, y se plantean alternativas como covarianza diagonal o esférica. |
| [1:04:05](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=3845s) | **Modelo de factor analysis con latente continua** | Se plantea z en R^k con k menor que d, x = μ + Lz + ruido con Ψ diagonal, y se define el objetivo de maximizar log p(x) en términos de μ, L y Ψ. |
| [1:10:14](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=4214s) | **Ejemplo de sensores de temperatura y detección de anomalías** | Se ilustra el modelo con sensores de temperatura en un edificio, donde pocos factores explican lecturas correlacionadas, y se propone usar p(x) para detectar anomalías como incendios. |
| [1:12:23](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=4343s) | **EM con latentes continuas y variantes del modelo** | Se aclara que EM no requiere z discreta (la suma pasa a integral), se discute fijar k como hiperparámetro y se mencionan variantes como probabilistic PCA con ruido isótropo. |
| [1:15:39](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=4539s) | **Reformulación con ruido aditivo y propiedad de escala-ubicación** | Se reescribe el modelo como x = μ + Lz + ε con ε ~ N(0, Ψ) y se justifica la equivalencia con la propiedad de escala y ubicación de las gaussianas. |
| [1:21:15](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=4875s) | **Distribución conjunta gaussiana de (x, z)** | Se calculan la media y la covarianza de la conjunta (z, x): media 0 y μ, covarianzas I, L^T, L y LL^T + Ψ, identificando observada x, latente z y parámetros μ, L, Ψ. |
| [1:28:29](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=5309s) | **Por qué no hay solución cerrada por MLE** | Se escribe la log-verosimilitud marginal de x, gaussiana con media μ y covarianza LL^T + Ψ, y se concluye que maximizarla directamente no tiene solución cerrada, por lo que se usa EM. |
| [1:31:48](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=5508s) | **E-step: posterior gaussiano p(z|x) y complemento de Schur** | Se obtiene p(z\|x) como gaussiana con media L^T(LL^T + Ψ)^-1(x - μ) y covarianza dada por el complemento de Schur, usando la fórmula de condicionales gaussianos. |
| [1:36:50](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=5810s) | **M-step de factor analysis: ELBO y cancelación de términos** | Se escribe el ELBO como esperanza y se eliminan los términos sin parámetros (log q y log p(z)), quedando solo log p(x\|z) para maximizar. |
| [1:43:15](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=6195s) | **Actualizaciones de L, μ y Ψ en el M-step** | Se derivan las expresiones cerradas de L (usando los momentos del posterior), μ como promedio de los x y Ψ como la diagonal de una matriz de covarianza ajustada, aclarando que no hace falta memorizarlas. |
| [1:49:39](https://www.youtube.com/watch?v=pA-bo8_HNy4&t=6579s) | **Advertencia sobre la forma correcta de describir EM** | Se aclara que la versión simplificada E-step = esperanza y M-step = maximización solo vale en modelos simples, y que el procedimiento correcto es construir el posterior en el E-step y maximizar el ELBO en el M-step. |

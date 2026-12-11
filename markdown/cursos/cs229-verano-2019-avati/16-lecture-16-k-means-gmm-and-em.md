# Lecture 16 - K-means, GMM, and EM

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 16 de 23 · 1 h 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=LmpkKwsyQj4)

## Resumen

La clase 16 de CS229 introduce el aprendizaje no supervisado, empezando por el algoritmo K-means y su interpretación como coordinate descent sobre la función de distorsión. Después presenta los Gaussian mixture models como generalización probabilística de K-means y GDA, y deriva el algoritmo EM a partir de la desigualdad de Jensen y el ELBO.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Aprendizaje no supervisado, K-means, Función de distorsión, Coordinate descent, Estimación de densidad, Gaussian mixture model (GMM), Variables latentes, Soft k-means, Expectation-maximization (EM), Desigualdad de Jensen, ELBO, Prior, posterior y evidence

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LmpkKwsyQj4) | **Presentación y contexto de la clase** | Se ubica la lección 16 dentro del curso y se anuncia el nuevo bloque de aprendizaje no supervisado con K-means, GMM y EM. |
| [00:35](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=35s) | **Repaso: supervisado, teoría del aprendizaje y RL** | Se recuerdan los temas previos: aprendizaje supervisado de X a Y, bias-variance y reinforcement learning con maximización de valor. |
| [01:37](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=97s) | **Qué es el aprendizaje no supervisado** | Se define el problema con un dataset de X sin etiquetas Y y el objetivo de encontrar estructura en los datos. |
| [02:44](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=164s) | **Clasificación vs clustering: ambigüedad y ejemplo de marketing** | Se contrasta la clasificación supervisada con el clustering, se discute la ambigüedad de las soluciones y se ilustra con segmentación de clientes. |
| [07:03](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=423s) | **Algoritmo K-means: inicialización y alternancia de pasos** | Se describe K-means con centroides inicializados al azar, asignación al centroide más cercano y recálculo de medias hasta converger. |
| [11:34](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=694s) | **Ejemplo visual de K-means y preguntas** | Se recorre con una visualización cómo evolucionan las asignaciones y los centroides, y se responden preguntas sobre usar clustering como clasificador. |
| [15:23](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=923s) | **Convergencia y función de distorsión** | Se define la función de distorsión J(C, mu) y se explica que K-means converge a un mínimo local de esa función. |
| [16:30](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=990s) | **K-means como coordinate descent y no convexidad** | Se interpreta K-means como coordinate descent sobre C y mu, y se explica por qué J no es convexa y el resultado depende de la inicialización. |
| [20:53](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=1253s) | **Estimación de densidad** | Se plantea el problema de estimar la densidad continua p(x) a partir de datos finitos y por qué es mal planteado sin supuestos. |
| [24:14](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=1454s) | **Mixture of Gaussians y generalización de GDA** | Se introduce el GMM como suma ponderada de gaussianas y se lo compara con GDA, quitando la etiqueta observada y la covarianza compartida. |
| [28:34](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=1714s) | **Motivación: detección de anomalías en manufactura** | Un ejemplo ficticio de piezas de avión muestra cómo estimar p(x) para detectar piezas anómalas que son normales en cada atributo por separado. |
| [31:46](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=1906s) | **Elección de k y adelanto de EM** | Se discute cómo elegir la cantidad de componentes k, se propone relacionarlo con bias-variance y se anuncia el framework EM. |
| [34:27](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=2067s) | **Modelo GMM con variables latentes y log-verosimilitud** | Se formaliza el modelo con z multinomial, x condicional gaussiano, la terminología de latent, prior y posterior, y la log-verosimilitud marginal. |
| [44:50](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=2690s) | **Pasos E y M del GMM como soft k-means** | Se presentan los pasos E (pesos w_ij por posterior vía Bayes) y M (actualización de pi, mu y Sigma), mostrando que con pesos one-hot se recupera K-means. |
| [56:21](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=3381s) | **Introducción al EM: MLE con variables latentes** | Se define EM como procedimiento para hacer maximum likelihood cuando parte de las variables no se observan, sin solución cerrada directa. |
| [59:17](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=3557s) | **Motivación: modelos generativos profundos** | Se conecta EM con VAE, GAN y modelos basados en flujos como marco conceptual común para entender estos métodos. |
| [1:00:20](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=3620s) | **Desigualdad de Jensen: definición e intuición** | Se define función convexa y la desigualdad de Jensen, con la intuición gráfica de la cuerda sobre la curva y el caso de igualdad. |
| [1:18:21](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=4701s) | **Ejemplos de funciones convexas y cóncavas** | Se repasan ejemplos como x², -x², rectas, exp(x) y log(x), y cómo se invierte la desigualdad para funciones cóncavas. |
| [1:22:32](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=4952s) | **Derivación del ELBO y condición de igualdad** | Se introduce una distribución q(z), se aplica Jensen a log p(x) para obtener el ELBO y se muestra que la igualdad vale cuando q es el posterior. |
| [1:39:20](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=5960s) | **Algoritmo EM general: pasos E y M** | Se escribe el EM general: el paso E fija q como posterior y el paso M maximiza el ELBO en theta, válido para cualquier modelo de variables latentes. |
| [1:42:11](https://www.youtube.com/watch?v=LmpkKwsyQj4&t=6131s) | **Intuición de cotas inferiores y convergencia del EM** | Se ilustra con un dibujo cómo cada ELBO toca log p(x) en theta actual, cómo las iteraciones llevan a un óptimo local, y se cierran preguntas sobre el cálculo del ELBO. |

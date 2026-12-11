# Lecture 13 - Expectation-Maximization Algorithms

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 14 de 21 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=rVfZHWTwXSA)

## Resumen

La clase inicia el bloque de aprendizaje no supervisado con clustering y el algoritmo k-means, y después presenta la detección de anomalías mediante density estimation con mezclas de gaussianas. La parte central desarrolla el algoritmo EM (expectation-maximization), su interpretación como cota inferior de la log-verosimilitud y su derivación con la desigualdad de Jensen.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Aprendizaje no supervisado, Clustering, k-means, Cluster centroids, Función de costo de k-means, Density estimation, Detección de anomalías, Mezcla de gaussianas, Variables latentes, Algoritmo EM, Desigualdad de Jensen, Cota inferior de la log-verosimilitud

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rVfZHWTwXSA) | **Logística del examen parcial y temario** | Se anuncian las fechas del parcial take-home, que cubre hasta EM inclusive, y la ausencia de sección el viernes. |
| [00:34](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=34s) | **Introducción al aprendizaje no supervisado y clustering** | Se diferencia el aprendizaje no supervisado del supervisado y se presenta la segmentación de mercado como caso de uso del clustering. |
| [02:40](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=160s) | **Animación del algoritmo k-means** | Se muestra de forma intuitiva cómo k-means alterna asignar puntos al centroide más cercano y mover los centroides al promedio de sus puntos hasta converger. |
| [05:20](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=320s) | **Formalización de los pasos de k-means** | Se escriben matemáticamente la inicialización aleatoria de los centroides, la asignación de cada ejemplo y la actualización de las medias, con una discusión sobre la norma L2. |
| [10:17](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=617s) | **Convergencia de k-means y función de costo** | Se define la función de costo como suma de distancias cuadradas a los centroides, que nunca crece en cada iteración y por eso garantiza convergencia. |
| [13:33](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=813s) | **Elegir k y mínimos locales en k-means** | Se explica que el número de clusters suele elegirse según la aplicación y que k-means puede quedar atrapado en mínimos locales, por lo que conviene correrlo varias veces. |
| [16:13](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=973s) | **Density estimation y detección de anomalías** | Se motiva el problema con motores de avión, redes de telecomunicaciones y seguridad informática, modelando p(x) y marcando como anomalía los ejemplos de baja probabilidad. |
| [21:39](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=1299s) | **Mezcla de gaussianas en un caso unidimensional** | Se plantea un ejemplo 1D donde los datos parecen venir de dos gaussianas, y se pregunta qué pasa si no se sabe de cuál proviene cada ejemplo. |
| [24:07](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=1447s) | **Variables latentes y máxima verosimilitud con z conocida** | Se define la variable latente z como multinomial con parámetros phi, se compara con GDA y se muestra que, si z fuera conocida, las estimaciones por MLE serían directas. |
| [29:53](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=1793s) | **Pasos E y M del algoritmo EM** | Se describe el paso E, que calcula w_ij como probabilidad posterior mediante Bayes, y el paso M, que reemplaza el indicador por w_ij en las fórmulas de MLE. |
| [36:59](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=2219s) | **EM como k-means con asignación blanda** | Se compara EM con k-means: en lugar de asignar cada punto a un solo centroide, EM reparte cada ejemplo con pesos probabilísticos. |
| [42:29](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=2549s) | **Interpretación de los pesos w_ij y preguntas** | Se responde a preguntas sobre el significado de los pesos como grado de pertenencia de cada ejemplo a cada gaussiana, con el ejemplo de las dos plantas de motores. |
| [45:50](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=2750s) | **Adelanto de factor analysis y motivación de la derivación** | Se anticipa que la clase siguiente tratará factor analysis para datos de muy alta dimensión y que hace falta una derivación rigurosa de EM. |
| [48:26](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=2906s) | **Desigualdad de Jensen para funciones convexas** | Se enuncia la desigualdad de Jensen, se ilustra con un ejemplo de dos puntos y una cuerda, y se aclara cuándo vale la igualdad. |
| [56:35](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=3395s) | **Jensen cóncava aplicada al logaritmo** | Se pasa a la forma cóncava de Jensen, aplicada a la función log, y se plantea el problema de estimar la densidad maximizando la log-verosimilitud con variables latentes. |
| [59:44](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=3584s) | **Idea geométrica de la cota inferior en EM** | Se muestra con un dibujo que el paso E construye una cota inferior que coincide con la log-verosimilitud en el valor actual de theta, y el paso M la maximiza. |
| [1:04:01](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=3841s) | **Construcción de la cota inferior con Q_i** | Se multiplica y divide por una distribución Q_i de z_i y se aplica Jensen para obtener una cota inferior de la log-verosimilitud, con una explicación de la esperanza. |
| [1:11:44](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=4304s) | **Elegir Q_i para que la cota sea ajustada** | Se exige que la cota sea tight en el theta actual, lo que lleva a elegir Q_i como la probabilidad posterior normalizada de z_i. |
| [1:17:38](https://www.youtube.com/watch?v=rVfZHWTwXSA&t=4658s) | **Algoritmo EM completo y por qué no maximizar directo** | Se resume EM como iteración de pasos E y M que maximiza una cota inferior, y se explica que maximizar la log-verosimilitud directamente no tiene solución analítica en mezclas de gaussianas. |

# K-Means, GMM (non EM), Expectation Maximization · Lecture 12

**CS229 — Machine Learning (Primavera 2022)** · Clase 12 de 19 · 1 h 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=LMZZPneTcP4)

## Resumen

La clase introduce el aprendizaje no supervisado a partir de k-means, un algoritmo heurístico de clustering que alterna asignación y actualización de centros, y discute por qué no garantiza el óptimo global, cómo inicializarlo (k-means++) y cómo elegir k. Después presenta los Gaussian Mixture Models como generalización con asignación blanda, los formaliza como modelos con variables latentes y deriva la intuición del algoritmo EM, cerrando con convexidad y la desigualdad de Jensen como base para la clase siguiente.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** aprendizaje no supervisado, k-means, asignación dura vs. asignación blanda, inicialización y k-means++, convergencia y mínimos locales, elección de k, Gaussian Mixture Model (GMM), variables latentes, algoritmo EM (paso E y paso M), máxima verosimilitud (MLE), regla de Bayes para responsabilidades, convexidad y desigualdad de Jensen

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LMZZPneTcP4) | **Panorama del curso y motivación del no supervisado** | Se presenta el plan de las próximas clases (k-means, GMM, ICA, weak supervision y self-supervised learning) y por qué el aprendizaje no supervisado es más difícil que el supervisado. |
| [02:37](https://www.youtube.com/watch?v=LMZZPneTcP4&t=157s) | **Supervisado vs. no supervisado: supuestos y garantías** | Se contrasta tener etiquetas con no tenerlas, y se explica que el no supervisado exige supuestos más fuertes sobre una estructura latente y ofrece garantías más débiles. |
| [06:12](https://www.youtube.com/watch?v=LMZZPneTcP4&t=372s) | **Formulación de k-means y notación de asignaciones** | Se define el problema con datos sin etiqueta y un k dado, y se introduce la asignación dura C_ij que mapea cada punto a exactamente un cluster. |
| [11:28](https://www.youtube.com/watch?v=LMZZPneTcP4&t=688s) | **Algoritmo de k-means: inicializar, asignar y actualizar** | Se describe el ciclo iterativo: centros aleatorios, asignación al centro más cercano, recálculo de cada centro como media de sus puntos y repetición hasta que no cambien las asignaciones. |
| [18:18](https://www.youtube.com/watch?v=LMZZPneTcP4&t=1098s) | **Convergencia de k-means y limitaciones** | Se explica que la distancia intra-cluster decrece monótonamente, por lo que el algoritmo termina, pero que puede quedar en un mínimo local porque encontrar el óptimo global es NP-hard. |
| [22:27](https://www.youtube.com/watch?v=LMZZPneTcP4&t=1347s) | **Inicialización de centros y k-means++** | Se muestra cómo la inicialización afecta el resultado y se presenta k-means++, que elige los centros iniciales según una estimación de densidad para obtener una aproximación con garantías. |
| [25:05](https://www.youtube.com/watch?v=LMZZPneTcP4&t=1505s) | **Cómo elegir k y uso práctico del clustering** | Se argumenta que no hay un k correcto único, que es una decisión de modelado guiada por el dominio, y se muestran usos como detectar estratificaciones ocultas y explorar datos, incluyendo clustering sobre embeddings. |
| [32:29](https://www.youtube.com/watch?v=LMZZPneTcP4&t=1949s) | **Motivación de GMM con datos astronómicos** | Se presenta un ejemplo de fotones de estrellas y cuásares sin etiquetas, y se introduce la idea de asignar cada punto a las fuentes mediante una probabilidad (asignación blanda) en lugar de una pertenencia fija. |
| [41:52](https://www.youtube.com/watch?v=LMZZPneTcP4&t=2512s) | **Mezcla de gaussianas en 1D y variables latentes** | Se modela un proceso generativo en una dimensión: primero se elige una fuente según sus probabilidades y luego se muestrea de su gaussiana, y se explica que la fuente es una variable latente no observada. |
| [47:09](https://www.youtube.com/watch?v=LMZZPneTcP4&t=2829s) | **Formalización del modelo GMM: z_i, phi y gaussianas** | Se escriben formalmente los parámetros: z_i como multinomial con parámetros phi, y x_i condicionada a z_i como gaussiana con media y varianza propias de cada componente. |
| [53:56](https://www.youtube.com/watch?v=LMZZPneTcP4&t=3236s) | **Muestreo del modelo e inversión por máxima verosimilitud** | Se ilustra el proceso de muestreo con un ejemplo numérico y se explica que el objetivo es invertirlo: encontrar los parámetros con mayor verosimilitud de haber generado los datos observados. |
| [1:03:18](https://www.youtube.com/watch?v=LMZZPneTcP4&t=3798s) | **Algoritmo EM: intuición y paso E** | Se presenta EM como análogo a k-means, y el paso E calcula las responsabilidades w_ij con la regla de Bayes, combinando la verosimilitud gaussiana con el peso phi de cada componente. |
| [1:14:12](https://www.youtube.com/watch?v=LMZZPneTcP4&t=4452s) | **Paso M y generalización de EM a variables latentes** | Se explica que el paso M estima phi, medias y varianzas con MLE usando las responsabilidades como pesos, y que EM es un patrón general para cualquier modelo con variables latentes. |
| [1:20:31](https://www.youtube.com/watch?v=LMZZPneTcP4&t=4831s) | **Convexidad y desigualdad de Jensen** | Se introduce la convexidad de conjuntos y funciones como preparación para la desigualdad de Jensen, que será la base para escribir EM como cotas inferiores de la verosimilitud. |
| [1:25:14](https://www.youtube.com/watch?v=LMZZPneTcP4&t=5114s) | **Resumen de la clase y cierre** | Se recapitulan las diferencias entre supervisado y no supervisado, k-means, GMM como generalización con probabilidades, y se anuncia la derivación completa de EM para la clase siguiente. |

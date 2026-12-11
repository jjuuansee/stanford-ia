# Lecture 15 - PCA and ICA

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 16 de 21 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=dyb_cFywuik)

## Resumen

La clase presenta PCA (análisis de componentes principales) como técnica no probabilística para reducir la dimensión de datos que viven en un subespacio de baja dimensión, y deriva su solución a partir de los autovectores de la matriz de covarianza. Después, el profesor muestra cuándo conviene y cuándo no usar PCA, y comienza a introducir ICA (análisis de componentes independientes) con el problema del cocktail party.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** PCA (análisis de componentes principales), Reducción de dimensión, Autovector principal y matriz de covarianza, Proyección ortogonal y maximización de varianza, Preprocesamiento: centrado y estandarización, Varianza retenida al elegir k, Reconstrucción desde la representación reducida, Factor analysis vs. PCA, ICA y problema del cocktail party, Ambigüedad de permutación y de signo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dyb_cFywuik) | **Introducción a PCA y contraste con factor analysis** | Se presenta el objetivo de la clase y se recuerda que factor analysis modela p(x) de forma probabilística, mientras que PCA no lo hace. |
| [02:13](https://www.youtube.com/watch?v=dyb_cFywuik&t=133s) | **Ejemplos motivadores de reducción de dimensión** | Se ilustra con la altura medida en centímetros y pulgadas, sensores de vibración en una máquina y habilidad y disfrute de pilotos de helicóptero. |
| [07:35](https://www.youtube.com/watch?v=dyb_cFywuik&t=455s) | **Preprocesamiento: centrado y estandarización de features** | Se explica por qué conviene restar la media y dividir por el desvío estándar de cada feature antes de aplicar PCA y otros algoritmos. |
| [09:23](https://www.youtube.com/watch?v=dyb_cFywuik&t=563s) | **Intuición geométrica: proyección y maximizar varianza** | Se compara una dirección buena con una mala comparando la suma de distancias cuadradas de proyección y la dispersión de los puntos proyectados, mostrando que ambas formas son equivalentes. |
| [14:41](https://www.youtube.com/watch?v=dyb_cFywuik&t=881s) | **Derivación de PCA a partir de la matriz de covarianza** | Se escribe la varianza de las proyecciones como uT Σ u con \|\|u\|\|=1 y se muestra que la solución es el autovector principal de Σ, usando Lagrange de forma intuitiva. |
| [22:22](https://www.youtube.com/watch?v=dyb_cFywuik&t=1342s) | **PCA en k dimensiones y reconstrucción de los datos** | Se generaliza a los k autovectores principales, se obtiene la representación y(i) de k números y se muestra cómo volver aproximadamente al espacio original. |
| [26:53](https://www.youtube.com/watch?v=dyb_cFywuik&t=1613s) | **Preguntas sobre implementación y sentido de la representación** | Se aclara que los autovectores se ordenan por autovalor, por qué se estandariza y cómo interpretar y(i) en el ejemplo de las alturas. |
| [31:46](https://www.youtube.com/watch?v=dyb_cFywuik&t=1906s) | **PCA para visualización y caso de electrodos en monos** | Se muestra cómo reducir datos de 50 dimensiones a 3 permitió visualizar la trayectoria de estados del cerebro de un mono durante una tarea de alcance. |
| [36:29](https://www.youtube.com/watch?v=dyb_cFywuik&t=2189s) | **Compresión de datos para eficiencia computacional** | Se argumenta que reducir la dimensión antes de un algoritmo costoso como SVM ahorra memoria, ancho de banda y cómputo. |
| [38:09](https://www.youtube.com/watch?v=dyb_cFywuik&t=2289s) | **Usos cuestionables: overfitting y detección de outliers** | Se discute usar PCA para reducir overfitting, que a menudo falla, y para detectar outliers, y se recomienda regularización en su lugar. |
| [40:15](https://www.youtube.com/watch?v=dyb_cFywuik&t=2415s) | **Reconocimiento facial y eigenfaces** | Se explica la idea de medir distancias en un espacio reducido de imágenes de caras y por qué los eigenfaces individuales se interpretan con mucha subjetividad. |
| [44:25](https://www.youtube.com/watch?v=dyb_cFywuik&t=2665s) | **Regla práctica: probar primero con los datos originales** | Se aconseja evaluar el algoritmo con x(i) antes de agregar PCA y usar la reducción solo si hace falta para visualizar o para ganar eficiencia. |
| [46:34](https://www.youtube.com/watch?v=dyb_cFywuik&t=2794s) | **Cuándo usar PCA o factor analysis y mapa de algoritmos no supervisados** | Se clasifican los algoritmos vistos según modelen p(x), sean probabilísticos o asuman clusters o subespacios, y se conecta EM con factor analysis y mezclas de gaussianas. |
| [53:25](https://www.youtube.com/watch?v=dyb_cFywuik&t=3205s) | **Clustering como categorización y limitaciones de interpretar componentes** | Se comparan los centroides de K-means, que son interpretables, con los autovectores de PCA, que son numéricamente inestables, aunque sí es estable el subespacio que generan. |
| [56:36](https://www.youtube.com/watch?v=dyb_cFywuik&t=3396s) | **Preguntas sobre overfitting, rotaciones y probabilidad en PCA** | Se responde que PCA casi no hace overfitting, que las bases deben ser ortogonales y que existe PPCA como versión probabilística. |
| [58:44](https://www.youtube.com/watch?v=dyb_cFywuik&t=3524s) | **Cuántas componentes retener: varianza explicada** | Se define la fracción de varianza retenida por los primeros k autovalores y se dan valores típicos de 90% a 99% para elegir k. |
| [1:01:46](https://www.youtube.com/watch?v=dyb_cFywuik&t=3706s) | **Motivación de ICA y el problema del cocktail party** | Se presenta ICA como búsqueda de ejes independientes y se plantea separar voces mezcladas que captan dos micrófonos. |
| [1:04:28](https://www.youtube.com/watch?v=dyb_cFywuik&t=3868s) | **Demo de separación de voces con ICA** | Se reproducen grabaciones de micrófonos mezclados y las fuentes separadas que ICA recupera, con los resultados imperfectos de una grabación real. |
| [1:07:14](https://www.youtube.com/watch?v=dyb_cFywuik&t=4034s) | **Modelo de ICA: fuentes, sonido y mezcla lineal** | Se formaliza x(i) = A s(i), con las fuentes s(i) como presiones de aire en el tiempo, y el objetivo de encontrar W = A^-1 para recuperar s. |
| [1:14:22](https://www.youtube.com/watch?v=dyb_cFywuik&t=4462s) | **Por qué ICA es posible: ambigüedades de orden y signo** | Se ilustra con un histograma de fuentes independientes uniformes que se transforma en un paralelogramo, y se explican las ambigüedades de permutación y de signo. |
| [1:17:57](https://www.youtube.com/watch?v=dyb_cFywuik&t=4677s) | **Preguntas finales y cierre sobre número de micrófonos** | Se plantea si el número de fuentes debe igualar al de micrófonos, se posterga esa discusión y se anuncia que el algoritmo de ICA se verá el miércoles. |

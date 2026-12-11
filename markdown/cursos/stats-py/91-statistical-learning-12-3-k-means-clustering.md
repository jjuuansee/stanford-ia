# Statistical Learning: 12.3 k means Clustering

**STATS-PY — Statistical Learning with Python** · Clase 91 de 108 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=ded_NQqOe7I)

## Resumen

La clase introduce el clustering como técnica para partir las observaciones en subgrupos homogéneos, y lo compara con PCA, que busca varianza en lugar de similitud. Presenta K-means en detalle: el objetivo de minimizar la variación intra-cluster, el algoritmo iterativo de centroides y sus límites por los mínimos locales. Cierra anticipando el clustering jerárquico y la dificultad de elegir K.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** clustering, K-means, clustering jerárquico, número de clusters K, PCA vs. clustering, segmentación de mercado, variación intra-cluster (WCV), distancia euclídea al cuadrado, centroides, algoritmo alternado de asignación, mínimo local vs. global, múltiples inicializaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ded_NQqOe7I) | **Clustering frente a PCA: similitud, no varianza** | Se define el clustering como búsqueda de subgrupos similares y se contrasta con PCA, que busca representaciones de baja dimensión que expliquen varianza. |
| [01:02](https://www.youtube.com/watch?v=ded_NQqOe7I&t=62s) | **Segmentación de mercado como aplicación del clustering** | Se ilustra con clientes agrupados por ingreso, ocupación y distancia a zonas urbanas, para decidir qué publicidad usar en cada grupo. |
| [02:05](https://www.youtube.com/watch?v=ded_NQqOe7I&t=125s) | **Panorama de K-means y clustering jerárquico** | Se presentan los dos métodos principales: K-means, que fija K de antemano, y el jerárquico aglomerativo, que muestra todos los valores de K. |
| [03:10](https://www.youtube.com/watch?v=ded_NQqOe7I&t=190s) | **Ejemplos visuales de K-means con K=2, 3 y 4** | Con datos simulados se muestra cómo K=2 recupera los grupos correctos, mientras que K mayor fuerza a partir grupos homogéneos. |
| [04:41](https://www.youtube.com/watch?v=ded_NQqOe7I&t=281s) | **Relación conceptual entre componentes principales y clusters** | Se señala que las variables que separan los clusters tienden a tener alta varianza, lo que conecta PCA con el clustering. |
| [05:14](https://www.youtube.com/watch?v=ded_NQqOe7I&t=314s) | **Notación: particiones no solapadas de observaciones** | Se formaliza el clustering como una partición de los índices 1 a n en K conjuntos disjuntos que cubren todo el conjunto. |
| [06:17](https://www.youtube.com/watch?v=ded_NQqOe7I&t=377s) | **Definición de buen clustering: variación intra-cluster** | Un buen clustering minimiza la variación dentro de cada grupo, de modo que los puntos de un mismo cluster queden cerca entre sí. |
| [07:22](https://www.youtube.com/watch?v=ded_NQqOe7I&t=442s) | **Formulación del problema de optimización** | Se escribe la variación intra-cluster como suma de distancias euclídeas al cuadrado entre pares y se plantea minimizar el total sobre todas las particiones. |
| [08:24](https://www.youtube.com/watch?v=ded_NQqOe7I&t=504s) | **Algoritmo de K-means: asignación y actualización de centroides** | Se describe el procedimiento alternado: asignar aleatoriamente los puntos a K clusters, calcular centroides y reasignar cada punto al centroide más cercano hasta estabilizar. |
| [09:59](https://www.youtube.com/watch?v=ded_NQqOe7I&t=599s) | **Ejemplo paso a paso del algoritmo K-means** | Con K=3 se sigue la evolución de la asignación inicial aleatoria, los centroides iniciales casi superpuestos y la convergencia a una solución final. |
| [12:07](https://www.youtube.com/watch?v=ded_NQqOe7I&t=727s) | **Por qué K-means siempre reduce el objetivo** | Se reescribe la variación pareada en términos de los centroides, lo que permite optimizar alternadamente sobre asignaciones y centroides, y cada paso baja el criterio. |
| [14:16](https://www.youtube.com/watch?v=ded_NQqOe7I&t=856s) | **Mínimo local frente a mínimo global** | Se explica que K-means converge a un mínimo local porque la función objetivo no es convexa, por lo que no garantiza el óptimo global. |
| [15:51](https://www.youtube.com/watch?v=ded_NQqOe7I&t=951s) | **Múltiples inicializaciones para elegir la mejor solución** | Como el resultado depende del punto de partida, se corre el algoritmo varias veces desde configuraciones aleatorias y se elige la de menor valor del criterio. |
| [16:52](https://www.youtube.com/watch?v=ded_NQqOe7I&t=1012s) | **Cierre: elegir K y paso al clustering jerárquico** | Se anticipa que la elección de K es un problema clave que también afecta al clustering jerárquico, tema de la siguiente sección. |

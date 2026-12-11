# Lecture 12.3 - Finding Frequent Subgraphs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 31 de 47 · 25 min · [Ver en YouTube](https://www.youtube.com/watch?v=kUv4gY5e0hg)

## Resumen

La clase presenta el problema de frequent subgraph mining: encontrar los subgrafos (motifs) que más se repiten en un grafo grande, algo computacionalmente muy costoso por la explosión combinatoria. Propone SPMiner, que usa un embedding en order embedding space para estimar frecuencias con GNNs y una búsqueda greedy que crece el motif nodo por nodo. Cierra con resultados experimentales que muestran que el método recupera los motifs más frecuentes con mucha más precisión y velocidad que los heurísticos aproximados.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** frequent subgraph mining, motifs, subgraph isomorphism, explosión combinatoria, frecuencia a nivel de nodo, node-anchored neighborhoods, order embedding space, SPMiner, búsqueda greedy por crecimiento de motif, violación total, super-graph region

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kUv4gY5e0hg) | **Del subgraph query al frequent subgraph mining** | Se conecta la clase anterior sobre predecir si un query graph es subgrafo de un grafo mayor con el nuevo objetivo de hallar subgrafos frecuentes. |
| [01:09](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=69s) | **Definición del problema y sus dos desafíos** | Se define encontrar los building blocks frecuentes de un grafo y se explica que hay que enumerar todos los subgrafos conectados de tamaño k y luego contar su frecuencia en el grafo objetivo. |
| [02:39](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=159s) | **Costo combinatorio del conteo de subgrafos** | Se muestra con un ejemplo de tamaño 3 cómo se cuentan instancias y por qué el problema equivale a subgraph isomorphism, con crecimiento super-exponencial que limita los métodos tradicionales a tamaños de 3 a 7. |
| [04:13](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=253s) | **Idea general: predecir frecuencias con GNNs y búsqueda guiada** | Se presentan las dos innovaciones: predecir la frecuencia de un query en vez de contarla y hacer crecer un subgrafo desde uno pequeño para evitar enumerar todos los patrones. |
| [06:20](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=380s) | **Setup formal y definición de frecuencia por nodo** | Se formaliza el problema con el grafo objetivo, k y r resultados, y se define la frecuencia a nivel de nodo con el ejemplo de la estrella, donde el ancla hace que la frecuencia sea 1. |
| [08:25](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=505s) | **Visión general del método SPMiner** | Se describe la arquitectura: descomponer el grafo en vecindarios anclados en cada nodo, codificarlos con una GNN y luego buscar motifs que crezcan iterativamente. |
| [10:00](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=600s) | **Estimación de frecuencia con order embedding space** | Se explica que la frecuencia de un query es la cantidad de vecindarios embebidos en su región superior derecha, lo que permite estimarla muy rápido sin hacer matching. |
| [13:42](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=822s) | **Búsqueda que arranca desde un nodo y crece** | Se parte de un nodo elegido al azar en el grafo objetivo, expandiendo su vecindario y agregando vecinos al motif mientras se mantiene alta la frecuencia estimada. |
| [16:17](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=977s) | **Objetivo y criterio de terminación del crecimiento** | Se define que el motif se construye para maximizar la cantidad de vecindarios en la región roja al llegar a tamaño k, y que al terminar se devuelve el motif con su frecuencia predicha. |
| [18:22](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=1102s) | **Violación total y heurística greedy de selección** | Se introduce la violación total como el número de vecindarios que no contienen el subgrafo, de modo que minimizarla equivale a maximizar la frecuencia, y se elige en cada paso el nodo que la reduce más. |
| [19:59](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=1199s) | **Resultados sobre los top-10 motifs frecuentes** | Se compara el método contra el conteo exacto usando como ground truth los motifs de tamaño 5 y 6, mostrando que SPMiner recupera casi todos los top-10 con frecuencias muy cercanas. |
| [22:39](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=1359s) | **Comparación con heurísticos y motifs de gran tamaño** | Se muestra que los métodos aproximados tradicionales fallan mucho más, por ejemplo en el décimo motif, y que el método también encuentra motifs grandes de tamaño 14 a 20 con frecuencias altas y bajo costo. |
| [23:39](https://www.youtube.com/watch?v=kUv4gY5e0hg&t=1419s) | **Resumen de subgrafos, motifs y mining neuronal** | Se repasan la importancia de los motifs como features, la dificultad combinatoria, el order embedding para predicción de isomorfismo y frecuencia, y la búsqueda guiada por embeddings que cierra el tratamiento de subgrafos. |

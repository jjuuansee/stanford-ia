# Lecture 19.2 - Hyperbolic Graph Embeddings

**CS224W — Machine Learning with Graphs** · Clase 59 de 60 · 31 min · [Ver en YouTube](https://www.youtube.com/watch?v=m2zoddmgvd0)

## Resumen

La clase presenta los embeddings hiperbólicos para representar grafos con estructura jerárquica o tipo árbol, que el espacio euclídeo no logra capturar bien porque el número de nodos crece exponencialmente con la profundidad. Explica la geometría hiperbólica (postulado de las paralelas, modelos de Poincaré e hiperboloide, geodésicas, espacio tangente y mapas exponencial y logarítmico) y cómo construir una GNN hiperbólica con agregación en el espacio tangente y curvatura aprendible por capa.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Embeddings hiperbólicos, Grafos tipo árbol y jerárquicos, Postulado de las paralelas, Modelo de Poincaré (bola), Modelo hiperboloide (Lorentz), Espacio tangente, Geodésicas, Curvatura negativa, Mapas exponencial y logarítmico, Producto de Minkowski, Agregación en el espacio tangente, Hiperbolicidad de Gromov

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=m2zoddmgvd0) | **Grafos tipo árbol y límites del espacio euclídeo** | Se muestra que en árboles binarios el número de nodos crece exponencialmente y las hojas se aglomeran, así que el espacio euclídeo no preserva bien las distancias. |
| [02:10](https://www.youtube.com/watch?v=m2zoddmgvd0&t=130s) | **Geometrías adecuadas según la estructura del grafo** | Se compara la geometría esférica para ciclos grandes, la euclídea para grillas y la hiperbólica para estructuras jerárquicas tipo árbol. |
| [03:49](https://www.youtube.com/watch?v=m2zoddmgvd0&t=229s) | **Postulado de las paralelas y geometría hiperbólica** | Se explica cómo la geometría hiperbólica rompe quinto postulado de Euclides, con infinitas rectas paralelas a una dada por un punto. |
| [05:51](https://www.youtube.com/watch?v=m2zoddmgvd0&t=351s) | **Modelo de Poincaré de la bola** | Se presenta el espacio hiperbólico como bola abierta euclídea, donde los triángulos tienen igual área y los nodos jerárquicos se ubican al centro y las hojas en el borde. |
| [08:35](https://www.youtube.com/watch?v=m2zoddmgvd0&t=515s) | **Modelo hiperboloide o de Lorentz** | Se describe el modelo hiperboloide, numéricamente más estable y con fórmulas más simples, equivalente al de Poincaré mediante una proyección uno a uno. |
| [10:40](https://www.youtube.com/watch?v=m2zoddmgvd0&t=640s) | **Tarea: link prediction y node classification con Poincaré embeddings** | Se define la tarea de representación de grafos y se muestra el embedding de Poincaré de Nickel (2018) sobre una base de conocimiento jerárquica. |
| [12:49](https://www.youtube.com/watch?v=m2zoddmgvd0&t=769s) | **Variedades Riemannianas, espacio tangente y geodésicas** | Se define la hiperbólica como variedad Riemanniana con producto interno y espacio tangente, y se introducen las geodésicas como caminos más cortos. |
| [14:54](https://www.youtube.com/watch?v=m2zoddmgvd0&t=894s) | **Curvatura negativa y radio de la bola** | Se relaciona la curvatura -1/K con el radio de la bola: al crecer K el espacio se vuelve euclídeo y con K chico la curvatura es más fuerte. |
| [17:02](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1022s) | **Producto de Minkowski y distancia hiperbólica** | Se presentan el producto de Minkowski, que tiene un signo negativo en la componente temporal, y la fórmula de distancia con arcosh. |
| [18:37](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1117s) | **Espacio tangente y geodésicas bajo curvatura** | Se muestra el espacio tangente en el polo del hiperboloide y cómo las geodésicas se curvan hacia el centro según la curvatura, aumentando la distancia. |
| [20:44](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1244s) | **Mapas exponencial y logarítmico** | Se explica cómo ir y volver entre el espacio tangente euclídeo y la variedad hiperbólica, para aplicar operaciones de redes neuronales. |
| [22:50](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1370s) | **Desafíos de una GNN hiperbólica y marco de mensajes** | Se plantean tres desafíos: mapear features euclídeas, agregar en hiperbólico y aprender la curvatura, y se describe el esquema mensaje-agregación-actualización por capa. |
| [24:24](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1464s) | **Agregación en el espacio tangente y operaciones de Möbius** | Se agregan los mensajes en el espacio tangente, y las operaciones lineales y de suma se definen con mapas exponencial y logarítmico, usando adición de Möbius. |
| [27:32](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1652s) | **Transporte paralelo, atención y actualización hiperbólica** | Se explica el transporte paralelo para sumar vectores sin perder norma, la agregación tipo GAT con pesos de atención y la actualización con cambio de curvatura entre capas. |
| [29:06](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1746s) | **Resultados, curvatura y hiperbolicidad de Gromov** | Se muestra que la GNN hiperbólica recupera mejor la estructura de árbol y que su rendimiento depende de la hiperbolicidad de Gromov del grafo. |
| [31:12](https://www.youtube.com/watch?v=m2zoddmgvd0&t=1872s) | **Resumen y cierre de la clase** | Se resumen la geometría hiperbólica, los modelos de Poincaré e hiperboloide, los mapas exponenciales y logarítmicos, y la curvatura aprendible por capa para equilibrar rendimiento y estabilidad. |

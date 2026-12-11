# Lecture 12.2 - Neural Subgraph Matching

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 30 de 47 · 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=4Ia5QzQ_QNI)

## Resumen

La clase presenta neural subgraph matching: en vez de resolver el matching combinatorio, se formula como una predicción binaria sobre si un grafo query es subgrafo de un grafo target. Para eso se descomponen los grafos en vecindarios node-anchored (k-hop), se embeben con una GNN y se usa un order embedding space donde la relación de subgrafo se lee como un orden de coordenadas. También se explican la pérdida max-margin y cómo generar ejemplos positivos y negativos para entrenar.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** subgraph matching, isomorfismo de subgrafos, frecuencia de motifs, predicción binaria con embeddings, vecindarios node-anchored, k-hop neighborhood y BFS, order embedding space, transitividad y antisimetría de la relación de orden, order constraint, max-margin loss, ejemplos positivos y negativos de entrenamiento, profundidad de muestreo (trade-off runtime y performance)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4Ia5QzQ_QNI) | **Repaso de motifs y planteo del problema de subgraph matching** | Se recuerdan las definiciones de network motif, subgrafo y frecuencia, y se define el problema de decidir si un query es subgrafo de un target grande. |
| [01:40](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=100s) | **Enfoque general: predicción con embeddings sobre vecindarios** | Se propone reemplazar el matching combinatorio por un problema de predicción: descomponer el target en vecindarios, embeberlos con una GNN y predecir sí o no según los embeddings. |
| [04:17](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=257s) | **Vecindarios node-anchored y k-hop** | Se explica por qué el matching se define con un nodo ancla que debe mapear a otro ancla, y cómo los vecindarios de k saltos alrededor de cada nodo sirven como unidades de comparación. |
| [06:56](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=416s) | **Por qué anclar y extracción de vecindarios con BFS** | Se justifica el uso de anclas para obtener correspondencias de nodos, y se muestra cómo generar los vecindarios del target y del query con breadth-first search y k entre 3 y 4. |
| [09:35](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=575s) | **Order embedding space: idea y propiedades** | Se define un espacio de embeddings no negativo con orden parcial tipo lower-left, y se muestra que sus propiedades de transitividad, antisimetría y cierre bajo intersección replican las de la relación de subgrafo. |
| [15:26](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=926s) | **Order constraint y pérdida max-margin** | Se formaliza la restricción de orden que debe cumplir un subgrafo y se define una pérdida max-margin diferenciable que penaliza sus violaciones para entrenar la GNN. |
| [19:39](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=1179s) | **Generación de ejemplos positivos y negativos** | Se describe cómo muestrear queries como subgrafos mediante BFS probabilístico y cómo corromperlos (quitando nodos o aristas) para obtener negativos, renovando los pares en cada iteración para evitar overfitting. |
| [22:16](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=1336s) | **Inferencia con un query nuevo** | Se explica el procedimiento en tiempo de consulta: embeber el ancla del query y compararla con cada ancla de los vecindarios del target para ver si queda en la posición lower-left. |
| [23:18](https://www.youtube.com/watch?v=4Ia5QzQ_QNI&t=1398s) | **Resumen: subgraph matching como problema de orden** | Se resume que, al forzar a la GNN a respetar la relación de subgrafo en el espacio de orden, la decisión de subgrafo se reduce a comparar coordenadas, lo que la hace rápida y eficaz en la práctica. |

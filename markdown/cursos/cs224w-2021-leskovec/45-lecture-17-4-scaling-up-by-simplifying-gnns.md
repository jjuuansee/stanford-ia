# Lecture 17.4 - Scaling up by Simplifying GNNs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 45 de 47 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=iTRW9Gh7yKI)

## Resumen

El video explica cómo escalar Graph Neural Networks simplificando la GCN: se elimina la no-linealidad, lo que permite precalcular los features agregados sobre la vecindad del grafo y entrenar solo una matriz de pesos con mini-batches de nodos aleatorios. Se analiza el costo en expresividad y por qué el modelo igual funciona bien en muchos benchmarks gracias a la homofilia.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Graph Convolutional Network (GCN), Simplified GCN (SGC), Matriz de adyacencia con self-loops, Normalización con matriz de grado D^-1, Precómputo de A~^k X, Mini-batch de nodos aleatorios, Expresividad y no-linealidad, Test de Weisfeiler-Lehman, Homofilia en grafos, Cluster-GCN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iTRW9Gh7yKI) | **Introducción: simplificar GNNs para escalar** | Se presenta la idea de escalar GNNs reduciendo su arquitectura como un enfoque ortogonal a los anteriores, y el trade-off con el espíritu del deep learning. |
| [00:37](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=37s) | **Quitar la no-linealidad y su costo en expresividad** | Se plantea que eliminar el ReLU de la GCN mantiene buen rendimiento en benchmarks, a costa de menor poder expresivo. |
| [01:40](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=100s) | **Repaso de la GCN por capas** | Se describe la actualización de embeddings por capas: promedio de vecinos con self-loop, transformación lineal y no-linealidad. |
| [02:11](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=131s) | **Forma matricial de la GCN con matriz de grado** | Se escribe la agregación de vecinos como producto matricial usando la matriz de adyacencia, la matriz de grado y su inversa. |
| [05:25](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=325s) | **Simplificación: quitar ReLU y desplegar la recursión** | Se elimina la no-linealidad de la ecuación matricial y se desenrolla la recursión de K capas hasta obtener A~^K X W. |
| [07:30](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=450s) | **Interpretación de A^k como caminos y vecindades** | Se explica que potenciar la matriz de adyacencia cuenta caminos y conecta el nodo con vecinos de k saltos. |
| [08:02](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=482s) | **Precómputo de features y embeddings lineales por nodo** | Se muestra que A~^k X no tiene parámetros, puede calcularse en CPU antes del entrenamiento, y que el embedding de cada nodo depende solo de su fila. |
| [10:43](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=643s) | **Resumen del SGC en dos pasos** | Se resume el método: un preprocesamiento único de la matriz X~ y un entrenamiento con mini-batches donde solo se aprende W. |
| [12:47](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=767s) | **Ventajas frente a Cluster-GCN: muestreo aleatorio** | Se comparan la simplicidad y estabilidad del muestreo aleatorio de nodos y la menor varianza de los gradientes frente a Cluster-GCN. |
| [13:49](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=829s) | **Pérdida de expresividad y teoría de WL** | Se explica que sin no-linealidad se pierden los resultados de computation graphs, el test de Weisfeiler-Lehman y el mapeo inyectivo. |
| [14:22](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=862s) | **Homofilia: por qué el SGC funciona igual** | Se define la homofilia como la tendencia de nodos conectados a compartir etiquetas y features, y cómo eso favorece el promedio de features. |
| [16:59](https://www.youtube.com/watch?v=iTRW9Gh7yKI&t=1019s) | **Cuándo falla el SGC y cierre** | Se explica que el modelo falla sin homofilia, que no se sabe de antemano, y que los benchmarks actuales son fáciles para este método. |

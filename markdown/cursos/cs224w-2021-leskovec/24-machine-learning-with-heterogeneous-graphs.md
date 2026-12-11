# Machine Learning with Heterogeneous Graphs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 24 de 47 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=uvrlKxj8HVU)

## Resumen

La clase presenta los grafos heterogéneos, donde nodos y aristas tienen tipos, y explica por qué conviene modelarlos con relaciones (tripletas nodo-arista-nodo). Se estudia en detalle Relational GCN (RGCN), con sus técnicas para reducir parámetros y su uso en link prediction, y después se introduce Heterogeneous Graph Transformer (HGT) como extensión basada en atención. Cierra con un marco de diseño para GNNs heterogéneas y con los benchmarks de Microsoft Academic Graph.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Grafo heterogéneo, Relación como tripleta (nodo, arista, nodo), RGCN (Relational GCN), Pesos específicos por tipo de relación, Block diagonal y basis decomposition, Link prediction con split de aristas, Negative sampling por corrupción de aristas, Hits@k y MRR, Microsoft Academic Graph (OGB), HGT (Heterogeneous Graph Transformer), Scaled dot-product attention, Design space de GNNs heterogéneas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=uvrlKxj8HVU) | **Agenda de la clase y anuncio de la propuesta** | Se presentan los temas del día (RGCN, HGT y design space) y se recuerda que la propuesta del proyecto vence hoy. |
| [01:10](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=70s) | **Motivación: tipos de nodos y de aristas** | Se explica por qué los grafos reales tienen tipos de nodos y aristas, con ejemplos como una red de citas entre papers y autores. |
| [05:21](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=321s) | **Relaciones como tripletas y definición formal** | Se define la relación como la tripleta (nodo inicial, arista, nodo final) y se formaliza el grafo heterogéneo con sus conjuntos de nodos, tipos, relaciones y aristas. |
| [11:14](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=674s) | **Ejemplos reales de grafos heterogéneos** | Se revisan ejemplos de grafos biomédicos, de vuelos, de e-commerce para recomendación y el Academic Graph, junto con una pregunta sobre relaciones con jerarquía. |
| [16:36](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=996s) | **Cuándo usar tipos o features de nodo** | Se discute si el tipo puede codificarse como feature con one-hot o si conviene modelarlo como tipo, considerando dimensiones distintas y pesos compartidos, junto con el costo computacional y de almacenamiento. |
| [23:36](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=1416s) | **De GCN a RGCN: un peso por tipo de relación** | Se parte de la ecuación de GCN y se extiende con una matriz de pesos por relación, sumando primero dentro de cada relación y después entre relaciones, con preguntas sobre tratar cada tipo como un grafo separado. |
| [35:52](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=2152s) | **Reducción de parámetros: block diagonal y basis** | Se explican dos formas de reducir la cantidad de pesos por relación, la matriz block diagonal y la basis decomposition, y se discute cuándo tiene sentido tener muchos tipos de aristas. |
| [41:42](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=2502s) | **Link prediction: split, scoring y negative sampling** | Se describe la separación de aristas en message, supervision, validación y test por cada relación, el scoring de aristas faltantes y la generación de negativos corrompiendo una arista positiva. |
| [51:48](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=3108s) | **Métricas de ranking para evaluar link prediction** | Se explica la evaluación por ranking de la arista positiva frente a los negativos, con Hits@k y reciprocal rank, y se aclara la función de pérdida por tipo de relación. |
| [55:23](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=3323s) | **Microsoft Academic Graph: split temporal y resultados** | Se presenta el benchmark MAG con sus cuatro tipos de nodos y aristas, la predicción de venue con split temporal y los resultados de RGCN frente al estado del arte. |
| [1:00:06](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=3606s) | **HGT: motivación desde GAT y costo de RGAT** | Se recuerda la atención de GAT, se explica que replicarla por cada relación es muy costoso y se repasa la idea de scaled dot-product attention con Q, K y V. |
| [1:03:42](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=3822s) | **HGT: atención y mensajes por tipo de nodo y arista** | Se muestra cómo HGT descompone la relación en tipo de nodo, tipo de arista y tipo de nodo, para reducir la cantidad de matrices de pesos, y se responde una pregunta sobre la notación de agregación. |
| [1:11:08](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=4268s) | **Resultados de HGT frente a RGCN en MAG** | Se comparan HGT y RGCN en Microsoft Academic Graph y se muestra que HGT usa aproximadamente un orden de magnitud menos parámetros y rinde mejor. |
| [1:12:14](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=4334s) | **Design space de GNNs heterogéneas** | Se extienden a grafos heterogéneos los componentes del design space (mensaje, agregación en dos etapas, MLPs por tipo de nodo, augmentation y estadísticas por relación). |
| [1:17:31](https://www.youtube.com/watch?v=uvrlKxj8HVU&t=4651s) | **Tareas de predicción y cierre de la clase** | Se repasa cómo aplicar predicción de nodos, aristas y grafos sobre grafos heterogéneos y se resumen las ideas clave: relación como tripleta y modelado separado por tipo. |

# Lecture 10.1-Heterogeneous & Knowledge Graph Embedding

**CS224W — Machine Learning with Graphs** · Clase 28 de 60 · 34 min · [Ver en YouTube](https://www.youtube.com/watch?v=Rfkntma6ZUI)

## Resumen

La clase presenta los grafos heterogéneos, con múltiples tipos de nodos y de relaciones, y cómo extender las GCN a una Relational GCN (RGCN) que usa transformaciones específicas por relación. Explica dos técnicas para reducir la cantidad de parámetros (matrices block diagonal y dictionary learning) y cómo se plantean la clasificación de nodos y la predicción de enlaces en knowledge graphs, con muestreo estratificado, negativos y métricas de ranking como MRR y Hits@K.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** grafos heterogéneos, knowledge graph, Relational GCN (RGCN), message passing, matrices de transformación por relación, block diagonal matrices, dictionary learning, knowledge graph completion, muestreo estratificado de aristas, negative sampling, scoring bilineal, MRR y Hits@K

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Rfkntma6ZUI) | **Introducción: grafos heterogéneos y knowledge graphs** | Se anuncia el temario: grafos heterogéneos, RGCN, knowledge graph embedding y knowledge graph completion, y se contrasta con los grafos de un solo tipo de nodo y de arista vistos hasta ahora. |
| [01:39](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=99s) | **Definición formal y ejemplos de grafos heterogéneos** | Se define el grafo heterogéneo como un conjunto de nodos y aristas tipados, con ejemplos biomédicos (enfermedades, drogas, proteínas) y de vuelos y aeropuertos. |
| [04:48](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=288s) | **Repaso de GCN y message passing en grafos dirigidos** | Se recuerda cómo los nodos agregan mensajes de sus vecinos según la dirección de las aristas, y la fórmula de una capa GCN con normalización por grado y no linealidad. |
| [08:33](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=513s) | **Relational GCN: una matriz W por tipo de relación** | Se introduce la RGCN, donde cada tipo de relación usa su propia matriz de transformación, con la fórmula de propagación que suma sobre relaciones y agrega la auto-conexión del nodo. |
| [13:19](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=799s) | **Problema: explosión de parámetros en RGCN** | Se calcula el tamaño de las matrices W por capa y por relación, y se explica que con miles de relaciones el modelo se vuelve grande y propenso al overfitting. |
| [15:57](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=957s) | **Reducción de parámetros con matrices block diagonal** | Se propone forzar una estructura block diagonal en W para reducir parámetros por un factor B, con la contrapartida de que dimensiones lejanas solo interactúan tras varias capas. |
| [18:37](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=1117s) | **Reducción de parámetros con dictionary learning** | Cada W_r se modela como combinación lineal de un diccionario de matrices base compartidas, de modo que cada relación solo aprende B escalares de importancia. |
| [22:25](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=1345s) | **Clasificación de nodos sobre embeddings de RGCN** | Se describe la cabeza de predicción para clasificar nodos en K clases mediante una transformación lineal seguida de softmax sobre el embedding de la RGCN. |
| [23:59](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=1439s) | **Split estratificado de aristas por tipo de relación** | Se explica por qué hay que dividir las aristas de cada relación por separado en message, supervision, validation y test, para que las relaciones raras aparezcan en todos los conjuntos. |
| [26:34](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=1594s) | **Scoring de enlaces con función bilineal por relación** | Para una arista candidata se toman los embeddings finales de los dos nodos y se calcula un score relation-specific con una forma bilineal, interpretable como probabilidad con sigmoide. |
| [28:08](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=1688s) | **Entrenamiento: negativos corrompiendo la cola** | Se generan aristas negativas reemplazando el nodo final de la arista supervisada, cuidando no usar pares ya existentes, y se optimiza una pérdida de cross-entropy con SGD. |
| [30:49](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=1849s) | **Evaluación en validación: ranking de aristas candidatas** | Con los edges de mensaje fijos, se puntúa la arista validada junto a sus negativos del mismo tipo y se verifica que quede arriba en el ranking. |
| [33:01](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=1981s) | **Métricas Hits@K y mean reciprocal rank** | Se definen Hits@K como la frecuencia con que la arista correcta cae en el top K y MRR como el promedio de 1/rango, con la regla de que valores más altos son mejores. |
| [34:05](https://www.youtube.com/watch?v=Rfkntma6ZUI&t=2045s) | **Resumen y extensiones a otras arquitecturas de GNN** | Se recapitula la RGCN, sus dos técnicas de escalado, la clasificación y la predicción de enlaces, y se señala que el enfoque por relación puede aplicarse a RGraphSAGE o R-GAT. |

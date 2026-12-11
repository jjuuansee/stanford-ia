# Lecture 12.1-Fast Neural Subgraph Matching & Counting

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 29 de 47 · 35 min · [Ver en YouTube](https://www.youtube.com/watch?v=lRCDpfJoMiE)

## Resumen

Esta clase de CS224W (Leskovec, 2021) presenta el problema de subgraph matching y subgraph counting, y cómo plantearlo como un problema de machine learning con embeddings y GNNs. Antes de llegar a eso, define subgraphs inducidos, isomorfismo de grafos, network motifs, su frecuencia y su significancia frente a modelos nulos como Erdős-Rényi y el configuration model, usando el Z-score.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** subgraph matching, subgraph counting, induced subgraph, non-induced subgraph, graph isomorphism, subgraph isomorphism, NP-hard, network motif, frecuencia de subgraphs (graph-level y node-level), modelo nulo, Erdős-Rényi random graph, configuration model, Z-score, perfil de significancia

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lRCDpfJoMiE) | **Presentación del problema de subgraph matching con redes neuronales** | Se introduce el objetivo de convertir un problema combinatorio clásico en un problema de machine learning usando embeddings y GNNs. |
| [00:35](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=35s) | **Bloques de construcción de grafos y ejemplo de moléculas** | Se compara el grafo con un objeto hecho de piezas tipo Lego y se muestra cómo las subestructuras comunes en moléculas determinan propiedades como la acidez. |
| [02:45](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=165s) | **Plan de la clase en tres pasos** | Se anticipa el recorrido: definir subgraphs y motifs, después usar GNNs para representar subgraphs y, por último, identificar subgraphs comunes en el espacio de embeddings. |
| [03:16](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=196s) | **Subgraphs inducidos por nodos y por aristas** | Se definen las dos formas de tomar un subgraph, según se elijan los nodos (y se tomen todas sus aristas) o se elijan las aristas (y se determinen los nodos), y cuándo conviene cada una. |
| [07:01](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=421s) | **Isomorfismo de grafos y subgraph isomorphism** | Se explica el isomorfismo como una biyección que preserva aristas, se extiende a la contención de un grafo dentro de otro y se señala que el problema es NP-hard. |
| [12:21](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=741s) | **Crecimiento de subgraphs y definición de network motifs** | Se muestra que la cantidad de subgraphs no isomorfos crece súper exponencialmente y se define motif como un patrón recurrente y significativo, inducido en pocos nodos. |
| [17:40](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=1060s) | **Frecuencia de subgraphs: nivel grafo y nivel nodo ancla** | Se definen dos formas de contar la frecuencia de un subgraph en el grafo objetivo: por conjuntos de nodos únicos o por cantidad de mapeos posibles de un nodo ancla. |
| [21:21](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=1281s) | **Significancia de motifs y modelos nulos** | Se justifica comparar frecuencias contra grafos aleatorios y se presentan los modelos Erdős-Rényi (n y p) y el configuration model (con la misma secuencia de grados). |
| [27:11](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=1631s) | **Z-score y perfil de significancia** | Se calcula el Z-score como la diferencia entre la frecuencia real y la media en grafos aleatorios, dividida por el desvío estándar, y se normaliza para obtener el perfil de significancia. |
| [31:30](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=1890s) | **Perfiles de motifs en redes reales** | Se comparan perfiles de significancia de redes web, sociales, de señalización y de otros tipos, y se interpreta por qué ciertos motifs (como el triángulo o los feed-forward loops) están sobre o subrepresentados. |
| [34:41](https://www.youtube.com/watch?v=lRCDpfJoMiE&t=2081s) | **Variaciones del concepto de motif y cierre** | Se mencionan extensiones a grafos dirigidos, coloreados y temporales, distintas definiciones de frecuencia y de null models, y se resumen las ideas clave: NP-hardness, motifs como bloques de construcción y el Z-score. |

# Lecture 9.2 - Designing the Most Powerful GNNs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 22 de 47 · 31 min · [Ver en YouTube](https://www.youtube.com/watch?v=B5y47gWt3co)

## Resumen

Clase de CS224W (Stanford, Leskovec, 2021) sobre cómo diseñar la GNN más expresiva. Se explica que la expresividad depende de la función de agregación de vecinos, que mean y max pooling pierden información, y que la agregación por suma con MLPs (GIN) es inyectiva. Luego se muestra la relación de GIN con el test de Weisfeiler-Lehman y se cierra con las limitaciones de message passing.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** expresividad de GNNs, función de agregación inyectiva, multi-set, mean pooling vs. max pooling vs. sum pooling, teorema de aproximación universal, GIN (Graph Isomorphism Network), test de Weisfeiler-Lehman (WL), color refinement, message passing, features de nodo indistinguibles

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=B5y47gWt3co) | **Expresividad de GNNs y agregación inyectiva** | Se plantea que la expresividad de una GNN depende de su función de agregación de vecinos, y que la inyectiva es la más expresiva. |
| [01:06](https://www.youtube.com/watch?v=B5y47gWt3co&t=66s) | **Agregación como función sobre multi-sets** | Se modela la agregación de vecinos como una función sobre multi-sets, que deben conservar toda la información de los hijos. |
| [03:12](https://www.youtube.com/watch?v=B5y47gWt3co&t=192s) | **Fallas de mean pooling en GCN** | Se muestra que el promedio no distingue multi-sets con la misma proporción de colores, usando features one-hot como ejemplo. |
| [06:45](https://www.youtube.com/watch?v=B5y47gWt3co&t=405s) | **Fallas de max pooling en GraphSAGE** | Se muestra que el máximo no distingue multi-sets con el mismo conjunto de colores distintos, por lo que no es inyectivo. |
| [08:49](https://www.youtube.com/watch?v=B5y47gWt3co&t=529s) | **Resumen: agregadores no inyectivos** | Se concluye que GCN y GraphSAGE pierden información al no ser inyectivos y por eso no son las GNN máximamente expresivas. |
| [09:52](https://www.youtube.com/watch?v=B5y47gWt3co&t=592s) | **Teorema para funciones inyectivas sobre multi-sets** | Se enuncia que toda función inyectiva sobre multi-sets puede escribirse como f aplicada a cada elemento, suma y luego φ, con intuición de conteo tipo one-hot. |
| [13:29](https://www.youtube.com/watch?v=B5y47gWt3co&t=809s) | **Modelar f y φ con MLPs y aproximación universal** | Se usan MLPs para aprender f y φ, justificado por el teorema de aproximación universal, y se define GIN como la GNN más expresiva de la clase. |
| [17:43](https://www.youtube.com/watch?v=B5y47gWt3co&t=1063s) | **Resumen del aporte de GIN con suma** | Se recapitula que la agregación por suma captura la estructura del grafo de cómputo y es mejor que mean o max. |
| [18:15](https://www.youtube.com/watch?v=B5y47gWt3co&t=1095s) | **Algoritmo WL y color refinement** | Se explica el test de Weisfeiler-Lehman como refinamiento iterativo de colores por hashing de vecinos, usando un ejemplo de dos grafos no isomorfos. |
| [23:01](https://www.youtube.com/watch?v=B5y47gWt3co&t=1381s) | **GIN como versión neuronal de WL** | Se escribe GIN como una actualización similar a WL, con ε aprendible, y se muestra que el one-hot con suma es inyectivo. |
| [26:16](https://www.youtube.com/watch?v=B5y47gWt3co&t=1576s) | **Equivalencia de expresividad entre GIN y WL** | Se concluye que GIN y WL tienen la misma expresividad, que es el límite superior para GNNs de message passing. |
| [27:49](https://www.youtube.com/watch?v=B5y47gWt3co&t=1669s) | **Cota superior y poder práctico de GIN** | Se explica que GIN alcanza la cota de WL, que distingue la mayoría de los grafos del mundo real. |
| [29:24](https://www.youtube.com/watch?v=B5y47gWt3co&t=1764s) | **Ranking de poolings y límites de message passing** | Se ordenan mean, max y sum por poder discriminativo y se cierra con que los nodos con igual computation graph no se distinguen sin features ricos o referencias. |

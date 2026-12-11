# Lecture 4.1 - PageRank

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 10 de 47 · 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=TU0ankRcHmo)

## Resumen

La clase presenta cómo representar un grafo como matriz y usa esa representación para definir PageRank, el algoritmo de link analysis que sostuvo el buscador de Google. Muestra que la importancia de los nodos puede leerse como la distribución estacionaria de un random walk, que coincide con el eigenvector principal de la matriz estocástica, y anticipa el método de power iteration para calcularla.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** PageRank, Link analysis, Grafo dirigido de la web, Matriz estocástica de adyacencia (column stochastic), Vector de importancia r, Random walk y random surfer, Distribución estacionaria, Eigenvector principal y eigenvalor 1, Eigenvector centrality, Katz centrality, Power iteration, Personalized PageRank y random walk with restarts

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=TU0ankRcHmo) | **Plan de la clase: grafos como matrices** | Se anuncia el recorrido: representar grafos como matrices, definir PageRank y random walks, y conectarlo con node embeddings como node2vec y DeepWalk. |
| [01:38](https://www.youtube.com/watch?v=TU0ankRcHmo&t=98s) | **Origen de PageRank y la web como grafo** | Se cuenta el contexto histórico de PageRank en Stanford y se modela la web como un grafo dirigido de páginas y hipervínculos, con citas y Wikipedia como ejemplos análogos. |
| [04:19](https://www.youtube.com/watch?v=TU0ankRcHmo&t=259s) | **Importancia de nodos y familia de link analysis** | Se plantea el problema de rankear páginas por su estructura de enlaces y se introducen PageRank, personalized PageRank y random walk with restarts como variantes de un mismo cálculo. |
| [06:27](https://www.youtube.com/watch?v=TU0ankRcHmo&t=387s) | **Links como votos y definición recursiva** | Se discute por qué los links entrantes valen más que los salientes y se llega a la idea recursiva de que la importancia de un nodo depende de la importancia de quienes lo enlazan. |
| [07:28](https://www.youtube.com/watch?v=TU0ankRcHmo&t=448s) | **Flujo de importancia y ejemplo de tres páginas** | Cada nodo reparte su importancia equitativamente entre sus links salientes, y se escriben las ecuaciones de un grafo pequeño de tres páginas con self-loop. |
| [11:14](https://www.youtube.com/watch?v=TU0ankRcHmo&t=674s) | **Matriz estocástica M y vector de rango** | Se construye la matriz M columna-estocástica con entradas 1/d_j y se define el vector r de importancias normalizado para que sume uno. |
| [13:22](https://www.youtube.com/watch?v=TU0ankRcHmo&t=802s) | **Ecuación matricial r = M·r** | Se muestra que el sistema de ecuaciones de flujo es equivalente a la forma matricial r = Mr, aplicada al ejemplo de tres nodos. |
| [15:00](https://www.youtube.com/watch?v=TU0ankRcHmo&t=900s) | **Random surfer y distribución de probabilidad** | Se modela un navegante aleatorio que elige links uniformemente y se define p(t) como la distribución de probabilidad de su posición en cada paso. |
| [19:48](https://www.youtube.com/watch?v=TU0ankRcHmo&t=1188s) | **Distribución estacionaria y equivalencia con PageRank** | Se argumenta que, al converger p(t) a un estado estable, esa distribución estacionaria cumple p = Mp, es decir, que PageRank es la distribución estacionaria del random walk. |
| [20:50](https://www.youtube.com/watch?v=TU0ankRcHmo&t=1250s) | **Conexión con eigenvector centrality** | Se compara la ecuación de PageRank con la de eigenvector centrality vista en la clase 2, notando que la diferencia está en el factor lambda y en usar M en lugar de la matriz de adyacencia A. |
| [22:23](https://www.youtube.com/watch?v=TU0ankRcHmo&t=1343s) | **PageRank como eigenvector principal y Katz** | Se muestra que r es el eigenvector asociado al eigenvalor 1 de M, se interpreta multiplicar repetidamente por M como alargar el paseo, y se lo relaciona con Katz centrality. |
| [25:01](https://www.youtube.com/watch?v=TU0ankRcHmo&t=1501s) | **Resumen y anticipo de power iteration** | Se recapitulan las tres miradas (random walk, flujo y eigenvectores) sobre el mismo objeto y se introduce power iteration como método escalable para calcular r. |

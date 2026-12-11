# Lecture 17.2 - GraphSAGE Neighbor Sampling

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 43 de 47 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=LLUxwHc7O4A)

## Resumen

La clase explica la idea central de GraphSAGE: armar minibatches con los computation graphs (vecindarios K-hop) de cada nodo en lugar de nodos sueltos, lo que permite entrenar GNNs en grafos enormes. Después presenta el neighborhood sampling, que limita la cantidad de vecinos por nodo para controlar el crecimiento exponencial y el costo, con sus trade-offs y estrategias de muestreo.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** GraphSAGE, Neighborhood aggregation, Computation graph, K-hop neighborhood, Minibatch de computation graphs, Stochastic gradient descent en grafos, Hub nodes y distribución de grado, Neighborhood sampling con fan-out H, Trade-off entre H y varianza del gradiente, Random walk with restart para muestreo, Balance entre batch size y factor de muestreo, Escalado a grafos industriales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LLUxwHc7O4A) | **Motivación: de full-batch a minibatches en GNNs** | Se explica que GraphSAGE cambió el modo de armar minibatches, antes limitados a grafos de miles de nodos por la memoria de la GPU, y que así se escala a decenas de miles de millones de nodos y aristas. |
| [01:05](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=65s) | **Computation graph y agregación de vecinos** | Se recuerda cómo una GNN genera embeddings agregando features de vecinos capa por capa, y cómo cada nodo tiene representaciones distintas según el nivel de la capa. |
| [02:39](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=159s) | **El embedding depende solo del vecindario K-hop** | Para un GNN de K capas, el embedding de un nodo depende únicamente de su vecindario de K saltos, así que el resto del grafo puede ignorarse al calcularlo. |
| [04:16](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=256s) | **Minibatches de computation graphs en lugar de nodos** | En vez de muestrear nodos, se muestrean M computation graphs completos, cada uno con su vecindario K-hop, y se cargan juntos en memoria para calcular la pérdida del minibatch. |
| [06:23](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=383s) | **SGD con minibatches basados en vecindarios** | Se describe la estrategia de entrenamiento: muestrear nodos, construir sus vecindarios K-hop, calcular embeddings y pérdida, y actualizar parámetros con SGD, cuyo gradiente es estocástico por el muestreo aleatorio. |
| [07:25](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=445s) | **Problemas: crecimiento exponencial y hubs** | Los computation graphs crecen exponencialmente con la profundidad, y los nodos hub de grado muy alto (como un país en un knowledge graph) hacen que el vecindario explote en tamaño. |
| [09:33](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=573s) | **Neighborhood sampling: limitar a H vecinos por nodo** | La solución es muestrear como máximo H vecinos de cada nodo en cada capa, de modo que el fan-out queda acotado aunque haya hubs en el grafo. |
| [10:36](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=636s) | **Muestreo aleatorio y costo acotado por H** | Se detalla el procedimiento de muestrear vecinos al azar en cada nodo del computation graph; el tamaño sigue creciendo exponencialmente con K, pero el fan-out queda limitado por H. |
| [11:36](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=696s) | **Trade-off al elegir H: eficiencia vs varianza** | Un H chico vuelve más eficiente la agregación pero hace el entrenamiento más inestable y con gradientes más ruidosos; agregar una capa multiplica el costo aproximadamente por H, así que valores como H entre 5 y 10 y K cercano a 5 suelen ser manejables. |
| [13:10](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=790s) | **Muestreo no uniforme con random walk with restart** | Como las redes reales tienen distribuciones de grado muy sesgadas, muestrear al azar trae nodos poco informativos; conviene elegir los H vecinos más importantes según sus scores de random walk with restart, lo que funciona mejor en la práctica. |
| [14:43](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=883s) | **Preguntas abiertas sobre estrategias de muestreo** | El docente señala que falta investigar sistemáticamente qué estrategias de muestreo de computation graphs funcionan mejor en cada caso, y que ese estudio sería importante para el campo. |
| [15:14](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=914s) | **Resumen del muestreo y robustez tipo dropout** | Se resume que el computation graph se construye por nodo, se poda para ganar eficiencia y que, al ser estocástico, el muestreo actúa como una forma de dropout que mejora la robustez del modelo. |
| [15:47](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=947s) | **Balance entre batch size y factor de muestreo** | Con muchas capas los computation graphs siguen siendo grandes, lo que obliga a batches chicos; y si la poda es excesiva el gradiente también se vuelve poco confiable, por eso hay que encontrar un equilibrio entre ambos. |
| [16:19](https://www.youtube.com/watch?v=LLUxwHc7O4A&t=979s) | **Uso industrial: Pinterest, Alibaba y escala** | Se cierra señalando que este enfoque de muestreo es el que usan las implementaciones industriales a gran escala de GNNs, como las de Pinterest y Alibaba. |

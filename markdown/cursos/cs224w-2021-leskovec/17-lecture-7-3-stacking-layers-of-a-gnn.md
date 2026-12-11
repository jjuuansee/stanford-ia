# Lecture 7.3 - Stacking layers of a GNN

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 17 de 47 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=ew1cnUjRgl4)

## Resumen

La clase introduce cómo apilar capas de una Graph Neural Network (GNN) de forma secuencial y el problema de over-smoothing que aparece al usar demasiadas capas, porque los receptive fields se solapan y los embeddings de nodos se vuelven parecidos. Luego propone formas de mejorar la expresividad sin aumentar la profundidad, como capas MLP de pre y post-procesamiento, y skip connections (incluyendo Jumping Knowledge Networks).

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** GNN multicapa, over-smoothing, receptive field, k-hop neighborhood, skip connections, mixture models, capas de pre y post-procesamiento, Jumping Knowledge Networks, profundidad vs. expresividad, message passing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ew1cnUjRgl4) | **Recap de capas GNN y apilado secuencial** | Se recuerda la capa GNN de transformación y agregación de mensajes y se introduce el apilado secuencial de capas, partiendo de las features crudas como embedding de capa 0. |
| [02:10](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=130s) | **Over-smoothing y profundidad de la GNN** | Se define over-smoothing como la convergencia de los embeddings de nodos a valores muy parecidos y se distingue la profundidad de una GNN de la profundidad de una CNN. |
| [03:14](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=194s) | **Receptive fields y solapamiento de vecindarios** | Se explica que el receptive field de un nodo en una GNN de K capas es su vecindario de K saltos, y que al aumentar la profundidad los vecindarios de dos nodos se solapan cada vez más. |
| [06:54](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=414s) | **Por qué el over-smoothing hace difícil distinguir nodos** | Si los receptive fields se solapan mucho, los nodos agregan la misma información de la misma forma y sus embeddings quedan muy similares, lo que dificulta diferenciarlos. |
| [07:58](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=478s) | **Elegir la cantidad de capas GNN** | Se propone analizar cuánta información se necesita para la predicción y elegir L algo mayor que el receptive field necesario, sin hacerlo innecesariamente grande. |
| [09:02](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=542s) | **Más expresividad dentro de cada capa** | Se propone reemplazar la transformación y la agregación lineales por MLPs de varias capas, para aumentar la expresividad sin agregar más saltos de mensajes. |
| [10:39](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=639s) | **Capas MLP de pre y post-procesamiento** | Se agregan capas MLP antes y después de las capas GNN para codificar features de entrada (por ejemplo con una CNN para imágenes) y razonar sobre los embeddings, útil en graph classification y knowledge graphs. |
| [12:15](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=735s) | **Skip connections para mitigar over-smoothing** | Se motiva que los embeddings de capas tempranas distinguen mejor los nodos y se introducen skip connections que suman el mensaje transformado con el mensaje sin transformar. |
| [13:50](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=830s) | **Skip connections como modelos de mezcla** | Se interpreta la red con skip connections como una combinación ponderada de capas, con 2^n caminos posibles de paso de mensajes para n skips. |
| [15:30](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=930s) | **Skip connections en una GCN** | Se muestra cómo agregar una skip connection a una capa GCN, sumando f(x) con el mensaje de la capa anterior antes de la no linealidad. |
| [16:34](https://www.youtube.com/watch?v=ew1cnUjRgl4&t=994s) | **Jumping Knowledge Networks** | Se presenta Jumping Knowledge Networks, que conecta embeddings de todas las capas con la capa final para que el modelo pondere información de vecindarios de distinto tamaño. |

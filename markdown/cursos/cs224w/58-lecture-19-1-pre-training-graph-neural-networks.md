# Lecture 19.1 - Pre-Training Graph Neural Networks

**CS224W — Machine Learning with Graphs** · Clase 58 de 60 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=JDW82csukhE)

## Resumen

La charla presenta el trabajo de pre-entrenamiento de redes neuronales sobre grafos (GNNs) para dominios científicos como química y biología, donde hay poca data etiquetada y los modelos fallan ante datos fuera de distribución. Propone pre-entrenar tanto los embeddings de nodos como los de grafos con tres métodos, y muestra que esta estrategia mejora el desempeño en tareas posteriores y evita el negative transfer.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** GNN para clasificación de grafos, Embeddings de nodos y pooling global, Escasez de datos etiquetados, Out-of-distribution prediction, Spurious correlations, Pre-training y fine-tuning, Negative transfer, Multi-task supervised pre-training, Attribute masking, Context prediction, Distributional hypothesis, GIN (Graph Isomorphism Network)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JDW82csukhE) | **GNNs para predecir propiedades de moléculas y proteínas** | Se presentan ejemplos de grafos científicos: moléculas, donde los nodos son átomos y las aristas son enlaces químicos, y redes de asociación de proteínas. |
| [01:10](https://www.youtube.com/watch?v=JDW82csukhE&t=70s) | **Repaso de clasificación de grafos con GNNs** | Se explica cómo se obtienen embeddings de nodos agregando información de vecinos, se hace pooling global y se aplica una capa lineal para predecir la propiedad del grafo entero. |
| [02:14](https://www.youtube.com/watch?v=JDW82csukhE&t=134s) | **Desafíos de ML en dominios científicos** | Se señalan dos problemas centrales: la escasez de datos etiquetados, que requieren experimentos de laboratorio costosos, y la predicción fuera de distribución, típica del descubrimiento científico. |
| [04:24](https://www.youtube.com/watch?v=JDW82csukhE&t=264s) | **Spurious correlations y el ejemplo de los osos** | Un clasificador de osos polares y pardos aprende a usar el fondo de la imagen en lugar del animal, lo que muestra por qué los modelos generalizan mal cuando cambia la distribución. |
| [05:28](https://www.youtube.com/watch?v=JDW82csukhE&t=328s) | **Inyectar conocimiento de dominio mediante pre-training** | La idea es preentrenar el modelo en tareas relacionadas donde hay abundancia de datos, y después hacer fine-tuning sobre la tarea downstream con pocos datos etiquetados. |
| [07:38](https://www.youtube.com/watch?v=JDW82csukhE&t=458s) | **Preguntas de investigación sobre pre-training de GNNs** | Se plantean dos preguntas: qué tan efectivo es pre-entrenar GNNs y cuál es la estrategia de pre-training más efectiva. |
| [08:09](https://www.youtube.com/watch?v=JDW82csukhE&t=489s) | **Pre-training supervisado multitarea en moléculas** | Se describe el experimento: pre-entrenamiento supervisado en más de 1000 bioensayos sobre 450.000 moléculas, transferido luego a ocho datasets pequeños evaluados con scaffold split. |
| [10:20](https://www.youtube.com/watch?v=JDW82csukhE&t=620s) | **Limitaciones de la estrategia ingenua y negative transfer** | El pre-training supervisado simple da mejoras limitadas y en algunos datasets rinde peor que un modelo inicializado al azar, lo que se llama negative transfer. |
| [10:52](https://www.youtube.com/watch?v=JDW82csukhE&t=652s) | **Pre-entrenar embeddings de nodos y de grafos** | La propuesta es entrenar a nivel local y global, porque los embeddings de nodos alimentan al embedding del grafo y ambos deben ser de buena calidad. |
| [12:59](https://www.youtube.com/watch?v=JDW82csukhE&t=779s) | **Presentación de los tres métodos de pre-training** | Se anticipan dos métodos auto-supervisados a nivel de nodo, attribute masking y context prediction, y un método supervisado a nivel de grafo. |
| [13:31](https://www.youtube.com/watch?v=JDW82csukhE&t=811s) | **Attribute masking a nivel de nodo** | Se enmascaran atributos de nodos, por ejemplo el tipo de átomo, y el GNN debe predecir la identidad original, lo que lo obliga a aprender química. |
| [14:36](https://www.youtube.com/watch?v=JDW82csukhE&t=876s) | **Context prediction con neighborhood y context graphs** | Se usan dos GNNs para codificar el subgrafo vecino y su contexto, maximizando el producto interno de pares verdaderos y minimizándolo en pares falsos, con una analogía a la distributional hypothesis de NLP. |
| [16:44](https://www.youtube.com/watch?v=JDW82csukhE&t=1004s) | **Pre-training supervisado a nivel de grafo** | Es el enfoque directo de la estrategia ingenua: entrenar sobre muchas etiquetas a nivel grafo para inyectar conocimiento de dominio. |
| [17:18](https://www.youtube.com/watch?v=JDW82csukhE&t=1038s) | **Estrategia completa en dos etapas de pre-training** | Primero se hace pre-training a nivel de nodo, luego a nivel de grafo supervisado, y finalmente se hace fine-tuning en la tarea downstream. |
| [17:49](https://www.youtube.com/watch?v=JDW82csukhE&t=1069s) | **Resultados frente a la estrategia ingenua** | La estrategia propuesta evita el negative transfer en los datasets problemáticos y supera de forma consistente a la línea base ingenua. |
| [18:22](https://www.youtube.com/watch?v=JDW82csukhE&t=1102s) | **GIN se beneficia más del pre-training** | El modelo más expresivo, GIN, obtiene la mayor ganancia con pre-training, lo que se interpreta como que captura más conocimiento de dominio a partir de grandes volúmenes de datos. |
| [19:27](https://www.youtube.com/watch?v=JDW82csukhE&t=1167s) | **Conclusiones sobre pre-training de GNNs** | Se resume que el pre-training es prometedor para la escasez de datos y la generalización fuera de distribución, y que pre-entrenar nodos y grafos da mejoras significativas en tareas diversas. |

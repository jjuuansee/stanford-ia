# Lecture 7.2 - A Single Layer of a GNN

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 16 de 47 · 40 min · [Ver en YouTube](https://www.youtube.com/watch?v=247Mkqj_wRM)

## Resumen

La clase explica cómo se define una capa de una graph neural network como dos operaciones: transformación y agregación de mensajes de los vecinos. Repasa arquitecturas clásicas como GCN, GraphSAGE y Graph Attention Networks, y cierra con técnicas generales de deep learning como batch normalization, dropout y funciones de activación.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** message passing, transformación de mensajes, agregación de mensajes, invariancia al orden de los vecinos, GCN (normalización por grado), GraphSAGE, normalización L2, Graph Attention Network (GAT), coeficientes de atención y softmax, multi-head attention, batch normalization, dropout, PReLU

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=247Mkqj_wRM) | **Componentes de una capa de GNN** | Se presenta la idea de comprimir los mensajes de los vecinos en dos pasos, transformación y agregación, y por qué la agregación debe ser invariante al orden. |
| [02:41](https://www.youtube.com/watch?v=247Mkqj_wRM&t=161s) | **Transformación de mensajes y funciones de agregación** | Se define el mensaje como una transformación lineal con la matriz W y se comparan agregadores como suma, promedio y máximo. |
| [05:19](https://www.youtube.com/watch?v=247Mkqj_wRM&t=319s) | **Mensaje propio del nodo y no linealidad** | Se incorpora el embedding previo del propio nodo con otra matriz B, combinándolo por concatenación o suma, y se aplica una activación no lineal. |
| [09:06](https://www.youtube.com/watch?v=247Mkqj_wRM&t=546s) | **GCN escrita como transformación y agregación** | Se reescribe la fórmula de la GCN en el marco de mensajes, mostrando que la normalización por el grado del nodo es el peso implícito de cada vecino. |
| [11:19](https://www.youtube.com/watch?v=247Mkqj_wRM&t=679s) | **GraphSAGE: agregadores arbitrarios y LSTM** | Se explica cómo GraphSAGE extiende la GCN con concatenación del propio embedding y distintos agregadores, incluido un LSTM y sus problemas de orden. |
| [14:29](https://www.youtube.com/watch?v=247Mkqj_wRM&t=869s) | **Normalización L2 de los embeddings** | Se explica que normalizar cada embedding a norma euclídea 1 estabiliza las escalas y puede mejorar el rendimiento. |
| [15:32](https://www.youtube.com/watch?v=247Mkqj_wRM&t=932s) | **Motivación de Graph Attention Networks** | Se plantea que en GCN y GraphSAGE todos los vecinos pesan igual, y que conviene aprender la importancia de cada mensaje con un peso de atención. |
| [18:38](https://www.youtube.com/watch?v=247Mkqj_wRM&t=1118s) | **Mecanismo de atención: coeficientes y softmax** | Se define un coeficiente de atención e_vu a partir de los embeddings de ambos nodos, se normaliza con softmax y se entrena junto con las matrices de transformación. |
| [24:28](https://www.youtube.com/watch?v=247Mkqj_wRM&t=1468s) | **Multi-head attention para estabilizar el entrenamiento** | Se usan varias funciones de atención con inicializaciones aleatorias distintas y se promedian sus agregaciones para lograr un aprendizaje más robusto. |
| [27:37](https://www.youtube.com/watch?v=247Mkqj_wRM&t=1657s) | **Beneficios de la atención y ejemplo en red de citas** | Se resumen ventajas como eficiencia, localidad e inductividad, y se muestra con una red de citas que la atención puede ser asimétrica. |
| [31:22](https://www.youtube.com/watch?v=247Mkqj_wRM&t=1882s) | **Resumen y módulos modernos de deep learning** | Se repasan los componentes de diseño de una capa de GNN y se anticipa que batch normalization, dropout y skip connections también pueden integrarse. |
| [32:26](https://www.youtube.com/watch?v=247Mkqj_wRM&t=1946s) | **Batch normalization en GNNs** | Se explica cómo centrar y escalar los embeddings de un mini-batch por coordenada, con parámetros entrenables gamma y beta, para estabilizar el entrenamiento. |
| [35:03](https://www.youtube.com/watch?v=247Mkqj_wRM&t=2103s) | **Dropout aplicado a la función de mensaje** | Se describe cómo dropout pone neuronas en cero durante el entrenamiento para evitar overfitting, aplicándolo a la capa lineal de los mensajes. |
| [36:41](https://www.youtube.com/watch?v=247Mkqj_wRM&t=2201s) | **Funciones de activación: ReLU, sigmoid y PReLU** | Se comparan ReLU, sigmoid y parametric ReLU, cuyo coeficiente negativo es entrenable y funciona mejor empíricamente. |
| [38:47](https://www.youtube.com/watch?v=247Mkqj_wRM&t=2327s) | **Cierre y herramienta GraphGym** | Se resumen las opciones de diseño de arquitecturas de GNN y se presenta GraphGym para probar combinaciones de forma sencilla. |

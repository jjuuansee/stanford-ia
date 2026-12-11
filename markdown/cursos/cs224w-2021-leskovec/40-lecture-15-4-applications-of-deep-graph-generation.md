# Lecture 15.4 - Applications of Deep Graph Generation

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 40 de 47 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=SdBk8fMmwUU)

## Resumen

El video explica cómo generar moléculas válidas, realistas y optimizadas para una propiedad, como la drug-likeness, usando generación secuencial de grafos. Presenta el método GCPN, que combina una GNN para decidir las acciones, reinforcement learning para dirigir la generación hacia el objetivo y aprendizaje supervisado para imitar moléculas reales. Lo compara con GraphRNN y cierra con resultados y posibles aplicaciones a otros tipos de grafos.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** Generación de moléculas tipo fármaco, GCPN (Graph Convolutional Policy Network), Reinforcement learning sobre grafos, Función objetivo como caja negra, Validez química, Recompensa instantánea y recompensa final, GraphRNN vs. GNN para elegir acciones, Embeddings de nodos y predicción de enlaces, Entrenamiento supervisado + policy gradient, Propiedades logP y QED, Completado de moléculas parciales, Generación secuencial de grafos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SdBk8fMmwUU) | **Introducción: generar moléculas tipo fármaco con grafos** | Se plantea la pregunta de si un modelo puede generar moléculas válidas, realistas y que optimicen una propiedad. |
| [00:35](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=35s) | **Requisitos: validez, realismo y propiedad objetivo** | Se define que las moléculas deben cumplir las reglas de la química, parecerse a fármacos reales y optimizar propiedades como la solubilidad. |
| [01:05](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=65s) | **GCPN: optimizar un objetivo tipo caja negra** | Se presenta el método GCPN y el problema de generar grafos que maximicen un criterio que solo se consulta como caja negra. |
| [04:11](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=251s) | **GCPN vs. GraphRNN: GNN frente a estado oculto** | Se comparan ambos modelos secuenciales: GCPN usa una GNN para decidir acciones y GraphRNN usa el estado oculto de una RNN, con más expresividad pero más costo en GCPN. |
| [06:19](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=379s) | **Embeddings de nodos y pasos del pipeline GCPN** | Se explica cómo se embeben los nodos del grafo parcial, se predicen enlaces para el nuevo nodo y se verifica la validez química de cada acción. |
| [07:55](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=475s) | **Recompensas por paso y recompensa final** | Se define una recompensa pequeña por cada acción válida y una recompensa grande al final según la calidad de la molécula. |
| [08:56](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=536s) | **Entrenamiento en dos etapas: supervisado y policy gradient** | Primero se entrena la política imitando grafos reales para aprender química y después se optimiza la recompensa con policy gradient. |
| [10:33](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=633s) | **Resultados: moléculas optimizadas y completadas** | Se muestran moléculas que optimizan logP y QED, y ejemplos de completar estructuras parciales para mejorar la solubilidad. |
| [11:39](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=699s) | **Resumen: generación secuencial con estado implícito y explícito** | Se resume que en GraphRNN el estado es implícito en la RNN y en GCPN es explícito, calculado sobre el grafo intermedio. |
| [13:12](https://www.youtube.com/watch?v=SdBk8fMmwUU&t=792s) | **Otras aplicaciones: mapas, ciudades y materiales** | Se propone extender la generación de grafos optimizados a redes de caminos, ciudades, materiales y otras propiedades. |

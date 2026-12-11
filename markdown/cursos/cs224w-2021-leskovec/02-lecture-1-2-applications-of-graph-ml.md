# Lecture 1.2 - Applications of Graph ML

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 2 de 47 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=aBHC6xzx9YI)

## Resumen

La clase de Stanford CS224W presenta aplicaciones de graph machine learning según el nivel de la tarea: nodos, pares de nodos, subgrafos y grafos completos. Muestra casos reales en biología, recomendación, farmacología, navegación, descubrimiento de drogas y simulación física. Entre ellos destacan AlphaFold para el plegamiento de proteínas y los tiempos de viaje estimados en Google Maps.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** graph machine learning, node classification, link prediction, graph classification, graph generation, graph neural network (GNN), plegamiento de proteínas (AlphaFold), grafo bipartito de recomendación, embeddings de nodos, predicción de efectos secundarios de drogas, estimación de tiempos de viaje, simulación de partículas con grafos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=aBHC6xzx9YI) | **Panorama de tareas en graph ML por nivel** | Se presentan las tareas a nivel de nodo, arista, subgrafo y grafo completo, como node classification, link prediction, clustering y graph generation. |
| [02:39](https://www.youtube.com/watch?v=aBHC6xzx9YI&t=159s) | **Plegamiento de proteínas con AlphaFold** | Se explica cómo predecir la estructura 3D de una proteína a partir de su secuencia de aminoácidos, representada como grafo espacial, y el avance logrado por AlphaFold. |
| [06:56](https://www.youtube.com/watch?v=aBHC6xzx9YI&t=416s) | **Sistemas de recomendación con grafos bipartitos** | Se muestra cómo usuarios e ítems forman un grafo bipartito y cómo aprender embeddings de nodos para recomendar, con ejemplos de Pinterest. |
| [09:36](https://www.youtube.com/watch?v=aBHC6xzx9YI&t=576s) | **Predicción de efectos secundarios entre drogas** | Se formula como link prediction en una red heterogénea de drogas, proteínas y efectos secundarios para predecir interacciones no conocidas, con validación parcial en literatura médica. |
| [13:56](https://www.youtube.com/watch?v=aBHC6xzx9YI&t=836s) | **Estimación de tiempos de viaje en Google Maps** | Se describe cómo los tramos de ruta se modelan como nodos de un grafo y una GNN predice el tiempo de llegada según el tráfico, algo ya usado en producción. |
| [15:29](https://www.youtube.com/watch?v=aBHC6xzx9YI&t=929s) | **Descubrimiento de antibióticos con graph classification** | Las moléculas se representan como grafos de átomos y enlaces, y una GNN clasifica miles de millones de candidatos para priorizar los que tienen efecto terapéutico. |
| [17:38](https://www.youtube.com/watch?v=aBHC6xzx9YI&t=1058s) | **Generación y optimización de moléculas** | Se muestra cómo modelos generativos de grafos crean moléculas nuevas con propiedades objetivo, como baja toxicidad o alta solubilidad, y cómo completar scaffolds existentes. |
| [18:41](https://www.youtube.com/watch?v=aBHC6xzx9YI&t=1121s) | **Simulación física de materiales con grafos de partículas** | Se describe un ciclo iterativo donde las partículas forman un grafo de proximidad y una GNN predice posiciones y velocidades futuras para simular deformaciones. |

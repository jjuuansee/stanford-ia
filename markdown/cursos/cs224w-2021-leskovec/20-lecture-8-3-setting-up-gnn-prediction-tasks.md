# Lecture 8.3 - Setting up GNN Prediction Tasks

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 20 de 47 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=ewEW_EMzRuo)

## Resumen

El video repasa el pipeline de diseño y entrenamiento de GNNs de la clase anterior y luego aborda cómo partir un dataset de grafos en train, validation y test. Explica por qué los grafos generan leakage, las configuraciones transductiva e inductiva, y los dos niveles de splits que requiere link prediction.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** message passing, fixed split vs random split, data leakage en grafos, setting transductivo, setting inductivo, split de graph classification, link prediction autosupervisado, supervision edges, message-passing edges, split transductivo de link prediction, conjuntos de aristas anidados, DeepSNAP y GraphGym

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ewEW_EMzRuo) | **Repaso del pipeline de diseño de GNNs** | Se recuerdan las decisiones de diseño de la clase anterior: input graph, capas GNN, node embeddings, prediction heads, loss, backpropagation y métricas de evaluación. |
| [01:41](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=101s) | **Splits fijos y aleatorios de train, validation y test** | Se distingue un split fijo, que se usa siempre igual, de un split aleatorio, donde se promedian resultados sobre varias particiones y se reporta el test solo al final. |
| [03:53](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=233s) | **Por qué partir grafos es distinto** | A diferencia de imágenes o documentos, los nodos no son independientes, porque cada predicción usa información de sus vecinos y eso puede filtrar datos del test set. |
| [05:29](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=329s) | **Settings transductivo e inductivo en node classification** | En el transductivo el grafo completo se observa en todos los splits y solo se separan las etiquetas, mientras que en el inductivo se cortan las aristas para obtener grafos independientes, con pérdida de información estructural. |
| [10:41](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=641s) | **Split inductivo en graph classification** | Como cada grafo es independiente, alcanza con repartir los grafos completos entre train, validation y test sin riesgo de leakage. |
| [11:11](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=671s) | **Link prediction y su carácter autosupervisado** | El objetivo es predecir aristas faltantes, y como no hay etiquetas dadas hay que crear las etiquetas y los splits ocultando algunas aristas del propio grafo. |
| [12:12](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=732s) | **Aristas de message passing y de supervisión** | Se separan las aristas que la GNN usa para calcular embeddings de las aristas de supervisión, que sirven solo para calcular la loss y evaluar al modelo. |
| [13:16](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=796s) | **Split inductivo de link prediction** | Cada split (train, validation y test) es un grafo independiente con sus propias aristas de message passing y de supervisión. |
| [14:19](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=859s) | **Split transductivo de link prediction con conjuntos anidados** | Sobre un único grafo se ocultan aristas de validation y de test, y los conjuntos de aristas quedan anidados: el grafo es más denso en cada etapa, de train a validation y de validation a test. |
| [15:52](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=952s) | **Interpretación temporal y los cuatro tipos de aristas** | El crecimiento progresivo del grafo se compara con una evolución en el tiempo, y se resume que el split transductivo usa cuatro tipos de aristas: message passing y supervisión de train, más validation y test. |
| [16:53](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=1013s) | **Herramientas DeepSNAP y GraphGym** | Se mencionan DeepSNAP y GraphGym como herramientas que automatizan la generación de splits y la gestión del pipeline completo de GNNs. |
| [17:24](https://www.youtube.com/watch?v=ewEW_EMzRuo&t=1044s) | **Cierre: resumen del pipeline de GNNs** | Se resumen los temas vistos en el curso: capas GNN, apilado de capas, feature y structure augmentation, y objetivos de aprendizaje con la forma de definir las tareas. |

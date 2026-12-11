# Lecture 8.2 - Training Graph Neural Networks

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 19 de 47 · 40 min · [Ver en YouTube](https://www.youtube.com/watch?v=eXIIH8YVxKI)

## Resumen

La clase explica cómo entrenar redes neuronales sobre grafos (GNNs) después de definir las capas de message-passing: qué cabezas de predicción usar (nodo, enlace o grafo), cómo agregar embeddings a nivel grafo (mean, max, sum y pooling jerárquico como DiffPool), y de dónde salen las etiquetas (supervisadas o autosupervisadas). Cierra con las funciones de pérdida (cross-entropy, MSE, max-margin) y las métricas de evaluación (accuracy, precision, recall, F1 y ROC AUC).

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** GNN training pipeline, prediction head, node embeddings, edge-level prediction, graph-level pooling, DiffPool, aprendizaje autosupervisado, cross-entropy, mean squared error, accuracy y clases desbalanceadas, precision, recall y F1, ROC AUC

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=4s) | **Contexto y pipeline de entrenamiento de GNNs** | Se recuerda lo visto (augmentación de features y de grafo) y se plantea qué falta: cómo pasar de embeddings a predicciones y pérdidas. |
| [02:06](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=126s) | **Prediction heads para nodos, aristas y grafos** | Se explica cómo una capa lineal sobre embeddings de nodo produce k-way predictions, y cómo predecir sobre pares de nodos con concatenación o producto punto. |
| [09:27](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=567s) | **Pooling global y pooling jerárquico** | Se comparan mean, max y sum pooling, se muestra con un ejemplo por qué el pooling global pierde información, y se introduce el pooling jerárquico basado en comunidades y DiffPool. |
| [17:46](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=1066s) | **Etiquetas supervisadas vs. autosupervisadas** | Se distingue entre etiquetas externas (fraude, toxicidad) y señales internas del propio grafo (clustering coefficient, link prediction), y se recomienda reducir tareas a node, edge o graph labeling. |
| [24:06](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=1446s) | **Funciones de pérdida: cross-entropy, MSE y max-margin** | Se explica cross-entropy con one-hot labels y softmax para clasificación, MSE para regresión, y losses de ranking como max-margin cuando importa el orden. |
| [31:31](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=1891s) | **Métricas de regresión y accuracy** | Se presentan RMSE y MAE para regresión, y se advierte que la accuracy engaña cuando las clases están desbalanceadas. |
| [34:10](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=2050s) | **Matriz de confusión, precision, recall y F1** | Se definen verdaderos y falsos positivos y negativos, precision y recall a partir de la matriz, y F1 como media armónica de ambos. |
| [36:47](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=2207s) | **Curva ROC y ROC AUC** | Se explica la curva TPR vs. FPR, que un clasificador aleatorio da 0.5 y uno perfecto da 1, y que el AUC equivale a la probabilidad de que un positivo tenga score mayor que un negativo. |
| [39:28](https://www.youtube.com/watch?v=eXIIH8YVxKI&t=2368s) | **Cierre y adelanto de la próxima clase** | Se resume el pipeline de entrenamiento y se anuncia que la próxima clase tratará cómo armar training, splits de train/test y datasets. |

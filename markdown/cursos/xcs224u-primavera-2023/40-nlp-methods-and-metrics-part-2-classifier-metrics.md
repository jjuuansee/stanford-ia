# NLP Methods and Metrics, Part 2: Classifier Metrics

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 40 de 50 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=mbL4uUNtZwY)

## Resumen

La clase trata sobre cómo elegir y leer métricas para clasificadores, usando una matriz de confusión de sentimiento ternario como ejemplo. Recorre accuracy, precision, recall, F-score y sus promedios (macro, weighted y micro), y sus limitaciones frente a clases desbalanceadas. Cierra con curvas precision-recall y average precision como alternativa que evita fijar un umbral de decisión.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Matriz de confusión, Decision rule y umbral, Support y desbalance de clases, Accuracy, Precision, Recall, F-score y parámetro beta, Macro average, Weighted average, Micro average, Cross-entropy y KL-divergence, Precision-recall curve, Average precision

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mbL4uUNtZwY) | **Introducción y elección de métricas según objetivos** | Se plantea que cada métrica codifica valores distintos, por lo que elegirla depende de las hipótesis, los datos y los objetivos del experimento. |
| [01:36](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=96s) | **Matriz de confusión y decision rule** | Se presenta una matriz de confusión ternaria con gold labels por fila y predicciones por columna, y se advierte que el umbral o regla de decisión cambia los resultados. |
| [03:10](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=190s) | **Accuracy y sus limitaciones** | Se define accuracy como la suma de la diagonal sobre el total y se muestra que, con clases muy desbalanceadas, queda dominada por la clase más frecuente y no tiene métrica por clase. |
| [04:46](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=286s) | **Cross-entropy, accuracy y sesgo hacia clases grandes** | Se explica que optimizar cross-entropy equivale implícitamente a optimizar accuracy, lo que favorece a las clases grandes, y se conecta con la KL-divergence para soft labels. |
| [06:19](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=379s) | **Precision: definición, valores y debilidad** | Se define precision por clase como aciertos sobre predicciones de esa clase, con el caso indefinido de división por cero, y se señala que se puede maximizar siendo muy cauto al predecir. |
| [07:22](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=442s) | **Recall y su dualidad con precision** | Se define recall por clase como aciertos sobre casos verdaderos de esa clase, y se advierte que se maximiza prediciendo siempre la clase, por lo que hay que balancearlo con precision. |
| [08:27](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=507s) | **F-score, media armónica y parámetro beta** | Se introduce F1 como media armónica de precision y recall, con beta para ponderar uno sobre el otro, y se critica que ignora los valores fuera de la fila y la columna de la clase. |
| [09:32](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=572s) | **Promedio macro de F-scores** | Se explica el macro average como promedio simple de F por clase, que trata a todas las clases por igual, lo cual es lo más usado en NLP pero puede premiar sistemas que sólo andan bien en clases chicas. |
| [11:06](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=666s) | **Promedio ponderado (weighted) de F-scores** | Se describe el weighted average, que pondera cada F1 por el support de la clase, por lo que se parece a accuracy y las clases grandes dominan el resultado. |
| [11:36](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=696s) | **Micro average y recomendación de promedios** | Se explica que el micro average equivale a accuracy en la clase positiva, se sugiere ignorarlo, y se recomienda macro o weighted, reservando accuracy para problemas totalmente balanceados. |
| [13:09](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=789s) | **Curvas precision-recall en lugar de un umbral fijo** | Se propone analizar curvas precision-recall que muestran los trade-offs para todos los umbrales posibles, en vez de depender de una única decisión de frontera. |
| [14:11](https://www.youtube.com/watch?v=mbL4uUNtZwY&t=851s) | **Average precision como resumen y cierre** | Se presenta average precision como resumen de la curva que no fija pesos entre precision y recall, y se la relaciona con el average precision de information retrieval. |

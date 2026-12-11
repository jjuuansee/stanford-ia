# Classifier Metrics

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 55 de 63 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=0RW-aV93Rns)

## Resumen

Christopher Potts explica las métricas de clasificación más usadas (accuracy, precision, recall, F-scores y sus promedios macro, weighted y micro) a partir de la matriz de confusión. Enfatiza que cada métrica codifica valores y supuestos distintos, con sus debilidades, y cierra con las curvas precision-recall y el average precision, que no dependen de un único umbral.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Matriz de confusión, Umbral de decisión, Support, Accuracy, Precision, Recall, F1 score, Macro-averaging, Weighted averaging, Micro-averaging, Curva precision-recall, Average precision

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0RW-aV93Rns) | **Métricas como codificación de valores y objetivos** | Potts plantea que elegir una métrica es un paso central para operacionalizar hipótesis y que a veces las métricas aceptadas distorsionan el progreso. |
| [01:38](https://www.youtube.com/watch?v=0RW-aV93Rns&t=98s) | **Matriz de confusión, umbral y support** | Se presenta la matriz de confusión, cómo el umbral convierte probabilidades en predicciones categóricas y la columna de support con el desbalance de clases. |
| [03:12](https://www.youtube.com/watch?v=0RW-aV93Rns&t=192s) | **Accuracy: definición, valor y debilidades** | Se define accuracy como la proporción de aciertos, se señala que ignora el tamaño de las clases y se relaciona con la cross-entropy loss. |
| [05:19](https://www.youtube.com/watch?v=0RW-aV93Rns&t=319s) | **Precision por clase y su debilidad** | Se explica precision como aciertos sobre predicciones de cada clase, el caso de división por cero y el riesgo de predecir poco una clase para inflarla. |
| [06:53](https://www.youtube.com/watch?v=0RW-aV93Rns&t=413s) | **Recall por clase y su debilidad** | Se explica recall como aciertos sobre casos verdaderos de cada clase y cómo se puede maximizar prediciendo siempre esa clase. |
| [08:27](https://www.youtube.com/watch?v=0RW-aV93Rns&t=507s) | **F-scores y sus limitaciones** | Se presenta el F1 como media armónica de precision y recall, con el parámetro beta, y se señala que ignora gran parte de la matriz y no normaliza por tamaño. |
| [09:59](https://www.youtube.com/watch?v=0RW-aV93Rns&t=599s) | **Macro-averaging de F1 y sus supuestos** | Se introduce la necesidad de un resumen único y se describe el macro-averaging como promedio aritmético de F1, asumiendo que todas las clases pesan igual. |
| [12:01](https://www.youtube.com/watch?v=0RW-aV93Rns&t=721s) | **Weighted averaging de F1 ponderado por support** | Se describe el promedio de F1 ponderado por el support de cada clase, donde las clases grandes dominan el resultado. |
| [13:03](https://www.youtube.com/watch?v=0RW-aV93Rns&t=783s) | **Micro-averaging y su relación con accuracy** | Se descompone la matriz en tres matrices binarias, se suman y se muestra que el F1 micro equivale numéricamente a accuracy, por lo que se concluye que la elección práctica está entre macro y weighted. |
| [15:08](https://www.youtube.com/watch?v=0RW-aV93Rns&t=908s) | **Curvas precision-recall sin umbral fijo** | Se explica cómo recorrer todos los umbrales posibles para trazar la curva precision-recall y visualizar el compromiso entre ambas métricas. |
| [16:10](https://www.youtube.com/watch?v=0RW-aV93Rns&t=970s) | **Average precision como resumen de la curva** | Se presenta average precision, implementada en Scikit-learn, como una forma de resumir la curva precision-recall en un único número sin fijar un umbral. |

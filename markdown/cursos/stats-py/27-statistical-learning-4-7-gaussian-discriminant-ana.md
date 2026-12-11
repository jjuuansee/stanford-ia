# Statistical Learning: 4.7 Gaussian Discriminant Analysis (Many Variables)

**STATS-PY — Statistical Learning with Python** · Clase 27 de 108 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=aUlTqhDtpnw)

## Resumen

El video extiende el análisis discriminante gaussiano de una variable a varias: muestra la densidad gaussiana multivariada, la función discriminante lineal, las fronteras de decisión y cómo estimarlas. Después aplica el método al dataset Iris de Fisher, convierte las funciones discriminantes en probabilidades y evalúa un clasificador de crédito con matriz de confusión, umbral y curva ROC.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Gaussiana multivariada, Matriz de covarianza, Análisis discriminante lineal (LDA), Función discriminante lineal, Frontera de decisión de Bayes, Dataset Iris de Fisher, Centroides y subespacio discriminante, Probabilidad a posteriori, Matriz de confusión, Null rate, Falsos positivos y falsos negativos, Umbral de clasificación, Curva ROC y AUC

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=aUlTqhDtpnw) | **Gaussianas multivariadas con dos variables** | Se presenta la densidad gaussiana con dos variables y cómo la correlación cambia la forma de la campana. |
| [01:03](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=63s) | **Fórmula de la densidad y matriz de covarianza** | Se introduce la fórmula general de la densidad multivariada y el rol de la matriz de covarianza como generalización de la versión univariada. |
| [01:33](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=93s) | **Función discriminante lineal en x** | Se muestra que la función discriminante, aunque parezca compleja, es lineal en x, y que se calcula una por clase eligiendo la mayor. |
| [03:09](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=189s) | **Contornos de densidad y fronteras de decisión** | Se dibujan contornos de densidad para tres clases y las fronteras de decisión de Bayes, que son las verdaderas cuando se conocen las densidades. |
| [04:46](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=286s) | **Estimación de parámetros y fronteras estimadas** | Se estiman medias y covarianzas a partir de los datos y se compara la frontera estimada con la real, que resulta muy parecida incluso con pocos puntos. |
| [05:17](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=317s) | **Dataset Iris de Fisher** | Se presenta el dataset Iris con tres especies y cuatro variables morfológicas, usado por Fisher en su primera descripción del LDA. |
| [06:52](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=412s) | **Visualización discriminante en dos dimensiones** | Se muestra cómo el LDA produce variables discriminantes que son combinaciones lineales de las originales y permiten un gráfico 2D con buena separación. |
| [07:54](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=474s) | **Centroides, distancia y subespacio de baja dimensión** | Se explica que el LDA clasifica midiendo distancia a los centroides teniendo en cuenta la covarianza, y que esos centroides viven en un subespacio de menor dimensión. |
| [08:55](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=535s) | **Límites del método con muchas variables** | Se advierte que con miles de features la matriz de covarianza se vuelve enorme y el análisis necesita modificaciones, que se verán más adelante en el curso. |
| [09:56](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=596s) | **Probabilidades a partir de funciones discriminantes** | Se muestra que las mismas simplificaciones valen para las probabilidades, por lo que el LDA da clasificación y probabilidades, con umbral 0.5 como en regresión logística. |
| [11:01](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=661s) | **Matriz de confusión en datos de crédito** | Se analiza un ejemplo de default de crédito con 10.000 muestras y se interpreta la matriz de confusión, con 2.75% de error, advirtiendo que es error de entrenamiento. |
| [12:39](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=759s) | **Null rate y errores asimétricos** | Se compara el error con la regla naive del null rate (3.33%) y se muestra que los errores están muy desbalanceados entre las clases. |
| [13:42](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=822s) | **Umbral de decisión y balance entre FP y FN** | Se definen falso positivo y falso negativo, y se muestra cómo bajar el umbral de probabilidad cambia el balance de errores según el caso, como en screening. |
| [16:20](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=980s) | **Curva ROC** | Se presenta la curva ROC como forma de resumir el comportamiento del clasificador para todos los umbrales, comparándola con la línea de no información. |
| [16:54](https://www.youtube.com/watch?v=aUlTqhDtpnw&t=1014s) | **Comparación de clasificadores y AUC** | Se explica que se comparan clasificadores mirando qué tan arriba a la izquierda queda su curva ROC, y que el área bajo la curva (AUC) resume ese criterio, siendo mayor mejor. |

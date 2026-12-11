# Statistical Learning: 9.Py Support Vector Machines

**STATS-PY — Statistical Learning with Python** · Clase 70 de 108 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=94wKFGS4Zm4)

## Resumen

Lab del capítulo 9 de Statistical Learning con Python sobre Support Vector Machines. Se usa el SVC de scikit-learn con kernel lineal y RBF, y se muestra cómo afectan los parámetros cost y gamma a los vectores de soporte, la frontera de decisión y el sobreajuste. Se ajustan los parámetros con GridSearchCV y se evalúa el modelo final con una matriz de confusión.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Support Vector Classifier (SVC), Parámetro cost (C), Vectores de soporte, Margen y frontera de decisión, Kernel lineal, Kernel RBF (gaussiano), Parámetro gamma, Regularización, Sobreajuste (overfitting), GridSearchCV y validación cruzada, Matriz de confusión

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=94wKFGS4Zm4) | **Introducción al lab del capítulo 9** | Se presentan los imports, el SVC de scikit-learn, la curva ROC y la función auxiliar plot_svm para visualizar fronteras. |
| [01:02](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=62s) | **Datos no separables y primer ajuste lineal** | Se genera un dataset de juguete con clases que no son separables y se ajusta un SVC con kernel lineal. |
| [03:08](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=188s) | **Efecto del parámetro cost sobre los vectores de soporte** | Se explica que un cost menor permite más puntos mal ubicados dentro del margen, lo que da más vectores de soporte y una solución más regularizada. |
| [05:49](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=349s) | **Selección de C con GridSearchCV** | Se usa validación cruzada con GridSearchCV sobre valores de C entre 0.01 y 100 para elegir el mejor estimador. |
| [07:25](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=445s) | **Análisis de resultados de la búsqueda y evaluación** | Se observa que varios valores de C dan la misma clasificación, se evalúa el mejor estimador con datos nuevos mediante matriz de confusión y se compara con un C muy pequeño. |
| [09:04](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=544s) | **Caso linealmente separable y estabilidad de la frontera** | Se separan más las medias de las clases, se obtienen muy pocos vectores de soporte y se discute que la frontera puede variar mucho con cambios en los datos. |
| [11:40](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=700s) | **Kernel RBF para fronteras no lineales** | Se introduce el kernel radial basis function, que combina funciones gaussianas centradas en los puntos para formar fronteras no lineales. |
| [12:43](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=763s) | **Ajuste RBF y efecto de gamma en el ancho** | Se crea un dataset más complejo con una nube roja entre dos azules, se hace train/test split y se ajusta el SVM con RBF, donde gamma controla el ancho de las funciones. |
| [15:26](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=926s) | **Interpretación de la frontera RBF y cost alto** | Se interpreta la frontera como la curva de nivel cero de una combinación de funciones gaussianas y se muestra que un cost alto genera fronteras más onduladas y sobreajuste. |
| [17:02](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=1022s) | **Búsqueda conjunta de cost y gamma** | Se usa GridSearchCV con una grilla de dos parámetros, cost y gamma, y se discute el costo computacional de grillas grandes. |
| [18:04](https://www.youtube.com/watch?v=94wKFGS4Zm4&t=1084s) | **Evaluación final del SVM con kernel RBF** | Se evalúa el mejor modelo RBF en el conjunto de test, con alrededor de 88% de accuracy, y se observa que la frontera resulta más suave. |

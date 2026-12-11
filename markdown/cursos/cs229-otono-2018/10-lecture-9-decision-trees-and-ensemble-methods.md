# Lecture 9 - Decision Trees and Ensemble Methods

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 10 de 21 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=wr9gUr-eWdA)

## Resumen

Clase de Raphael Townshend (en reemplazo de Andrew Ng) sobre decision trees y métodos de ensemble. Explica cómo se construyen los árboles por particionado recursivo y qué criterios de pérdida usar para los splits, incluyendo regresión, variables categóricas y regularización por poda. Luego presenta por qué ensamblar modelos reduce la varianza, y cubre bagging, random forests y boosting (AdaBoost).

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** decision trees, particionado recursivo greedy, misclassification loss, cross-entropy loss, Gini, árboles de regresión, poda (pruning) con validación, varianza vs. sesgo, bagging y bootstrap, random forests, boosting y AdaBoost, decision stumps

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wr9gUr-eWdA) | **Introducción y ejemplo del clasificador de esquí** | Se presenta el temario (árboles, ensembles, bagging, random forests y boosting) y se motiva el árbol con un clasificador que decide si se puede esquiar según mes y latitud. |
| [03:17](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=197s) | **Particionado recursivo y criterio de split** | Se define el split como una función de feature y umbral, y el árbol como un proceso top-down y greedy que va partiendo el espacio de entrada. |
| [08:07](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=487s) | **Pérdida por clasificación errónea y ganancia del split** | Se define la pérdida de una región como 1 menos la proporción de la clase mayoritaria y se plantea elegir el split que más reduzca la pérdida ponderada de los hijos. |
| [12:50](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=770s) | **Por qué misclassification loss es insensible** | Con un ejemplo de 900 positivos y 100 negativos se muestra que dos splits claramente distintos dan la misma pérdida, lo que motiva usar otra métrica. |
| [15:51](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=951s) | **Cross-entropy y la intuición de teoría de la información** | Se define la cross-entropy loss como suma de p log p, interpretada como la cantidad de bits necesarios para comunicar la clase, y se responden dudas sobre la base del logaritmo. |
| [22:15](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=1335s) | **Interpretación geométrica de las pérdidas y concavidad** | Se muestra gráficamente que la cross-entropy es estrictamente cóncava, por lo que cualquier split con cambio de proporciones gana información, mientras la misclassification es lineal por tramos; también se menciona Gini. |
| [30:17](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=1817s) | **Árboles de regresión y predicción por la media** | Se extiende el árbol a regresión, prediciendo en cada hoja la media de los valores y usando squared loss como criterio. |
| [35:15](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=2115s) | **Variables categóricas y costo de los splits** | Se explica cómo los árboles manejan variables categóricas considerando subconjuntos de categorías, con un costo de 2^q splits que se vuelve intratable salvo casos especiales como la clasificación binaria. |
| [37:55](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=2275s) | **Regularización: heurísticas y poda con validación** | Se presentan heurísticas como tamaño mínimo de hoja y profundidad máxima, y se argumenta que cortar por mínima reducción de pérdida es riesgoso, por lo que conviene crecer el árbol completo y podarlo usando un conjunto de validación. |
| [42:36](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=2556s) | **Complejidad en tiempo de entrenamiento y test** | Se analiza que el costo de inferencia es O(d) y el de entrenamiento O(nfd), con d típicamente menor a log n, lo que hace al método bastante rápido. |
| [47:43](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=2863s) | **Limitaciones de los árboles y resumen de ventajas** | Se muestra que los árboles no capturan bien estructuras aditivas (como una frontera diagonal) y se resumen pros (interpretables, rápidos, manejan categóricas) y contras (alta varianza, overfitting, baja precisión). |
| [51:09](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=3069s) | **Por qué ensamblar: varianza de promedios y decorrelación** | Se deriva que la varianza de la media de variables i.i.d. baja como sigma²/N y que con correlación rho la reducción está limitada, por lo que conviene tener muchos modelos poco correlacionados. |
| [59:10](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=3550s) | **Bagging: bootstrap y agregación de modelos** | Se explica el bootstrap como muestreo con reemplazo desde el conjunto de entrenamiento y cómo bagging entrena un modelo por muestra y promedia sus predicciones. |
| [1:05:28](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=3928s) | **Análisis bias-varianza del bagging** | Se muestra que bagging reduce la varianza al decorrelar los modelos, con un leve aumento del sesgo por el submuestreo, y que agregar más bootstraps no produce overfitting. |
| [1:11:23](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=4283s) | **Random forests: bagging de árboles con features aleatorias** | Se combina bagging con árboles y se agrega aleatoriedad en cada split al considerar solo una fracción de los features, para decorrelar aún más los árboles. |
| [1:15:06](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=4506s) | **Boosting, reponderación de ejemplos y AdaBoost** | Se explica boosting como reducción de sesgo con decision stumps que se entrenan secuencialmente reponderando los errores, combinados con pesos alpha; se mencionan AdaBoost, XGBoost y gradient boosting como variantes, y se cierra la clase. |

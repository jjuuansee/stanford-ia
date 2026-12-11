# Statistical Learning: 8.R.1 Fitting Trees

**STATS-R — Statistical Learning with R** · Clase 60 de 104 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=GHXUm7GnGGE)

## Resumen

El video introduce los árboles de decisión en R usando el dataset car seats, con una variable de respuesta binaria creada a partir de sales. Muestra cómo ajustar el árbol, leer e imprimir sus nodos, separar train y test, y podarlo con cross-validation para obtener un modelo más simple e interpretable. Cierra anticipando random forests y boosting, que suelen predecir mejor que un árbol solo.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** árboles de decisión, variable binaria, fórmula con dot notation (. - sales), nodos terminales, deviance binomial, división train/test, predict con type = 'class', matriz de confusión, tasa de error de clasificación, poda (pruning), cross-validation 10-fold, cost-complexity parameter, varianza de árboles grandes, random forests y boosting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=GHXUm7GnGGE) | **Presentación y carga de paquetes en R** | Se presentan los árboles de decisión y random forests, se cargan los paquetes (incluido tree) y se usa el dataset car seats en RStudio. |
| [00:34](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=34s) | **Creación de la variable binaria high** | Se revisa el histograma de sales y se crea high con ifelse (sales menor a 8 vs. no) para agregarla al data frame. |
| [01:37](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=97s) | **Ajuste del árbol y revisión del summary** | Se ajusta tree con high ~ . - sales, excluyendo sales porque high se deriva de ella, y se revisa el summary con la deviance binomial. |
| [02:09](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=129s) | **Graficar el árbol y leer sus nodos** | Se grafica el árbol anotado y se explica cómo leer las variables de división, los valores de corte y las etiquetas yes/no de los nodos terminales según el voto mayoritario. |
| [03:16](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=196s) | **Impresión detallada del árbol** | Se imprime el árbol para ver cada nodo numerado, con sus observaciones, deviance y proporciones de yes/no, lo que sirve para extraer detalles. |
| [04:53](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=293s) | **División en training y test set** | Se fija una semilla y se muestrean 250 de las 400 observaciones para entrenamiento, y se reajusta el árbol con subset = train. |
| [06:00](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=360s) | **Predicción sobre el test set** | Se usa predict con type = 'class' sobre los datos de test, es decir las observaciones que no están en train, para obtener las etiquetas predichas. |
| [07:03](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=423s) | **Matriz de confusión y error del árbol grande** | Se arma la tabla de clasificación sobre test y se calcula la tasa de error, señalando que un árbol muy frondoso puede tener demasiada varianza. |
| [07:35](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=455s) | **Poda con cross-validation por error de clasificación** | Con cv.tree (10-fold, misclassification) se obtienen los tamaños y los cost-complexity parameters, y el gráfico muestra que el error baja y luego sube. |
| [08:38](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=518s) | **Elección del tamaño 13 y reevaluación** | Se poda el árbol a tamaño 13, que queda más chico y legible, y se vuelve a evaluar en test, con una caída mínima de aciertos. |
| [09:46](https://www.youtube.com/watch?v=GHXUm7GnGGE&t=586s) | **Conclusiones: interpretabilidad frente a predicción** | Los árboles chicos son fáciles de explicar pero suelen predecir peor, por eso la próxima clase ve random forests y boosting. |

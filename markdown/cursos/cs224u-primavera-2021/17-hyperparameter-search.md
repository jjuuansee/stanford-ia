# Hyperparameter Search

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 17 de 63 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=sO3gWU7y9Ws)

## Resumen

Christopher Potts presenta la búsqueda de hiperparámetros para clasificadores de sentiment analysis: qué los distingue de los parámetros, por qué hay que optimizarlos sin tocar el test set y cómo hacerlo con grid search y cross-validation en la base de código. Luego explica cómo comparar dos modelos con tests estadísticos, Wilcoxon signed-rank y McNemar, y cuándo conviene usar cada uno.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** parámetros vs. hiperparámetros, búsqueda de hiperparámetros (grid search), cross-validation de cinco pliegues, regularización L1 y L2, conjuntos de train, dev y test, macro F1, test de Wilcoxon signed-rank, test de McNemar, significancia estadística y hipótesis nula, comparación controlada de modelos, regresión logística vs. naive Bayes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sO3gWU7y9Ws) | **Introducción a la serie sobre sentiment analysis** | Potts anuncia que la clase cubre búsqueda de hiperparámetros y comparación de clasificadores como parte 6 de la serie. |
| [00:03](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=3s) | **Parámetros vs. hiperparámetros: definiciones** | Se define que los parámetros se aprenden durante la optimización, mientras que los hiperparámetros quedan fuera de ella y hay que elegirlos externamente. |
| [01:06](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=66s) | **Ejemplos de hiperparámetros en distintos modelos** | Se dan ejemplos como la dimensionalidad de GloVe y LSA, la regularización, el tamaño de capas ocultas, la tasa de aprendizaje y la función de activación. |
| [02:08](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=128s) | **Por qué optimizar hiperparámetros para comparar modelos** | Potts argumenta que cada modelo debe compararse en su mejor configuración posible, porque de lo contrario la comparación no es persuasiva. |
| [03:13](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=193s) | **Regla: tuning solo con train y development** | Los hiperparámetros se ajustan únicamente con datos de train y dev, se fijan después y nunca se optimizan sobre el test set. |
| [03:44](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=224s) | **Grid search con cross-validation en el código** | Se muestra cómo un wrapper de regresión logística explora una grilla de bias, regularización L1 o L2 con cinco pliegues, sin cambiar la interfaz de sst.experiment. |
| [05:17](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=317s) | **Cuándo hace falta una comparación estadística** | Si la diferencia entre el baseline y el modelo favorito es chica o podría deberse a la suerte, conviene hacer un test de comparación de clasificadores. |
| [06:20](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=380s) | **Wilcoxon signed-rank vs. McNemar** | Wilcoxon, recomendado por Demšar 2006, requiere muchas corridas en distintos splits, mientras que McNemar sirve con una sola corrida y usa las matrices de confusión, aunque es un argumento más débil. |
| [07:25](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=445s) | **Comparar con una sola variable a la vez** | Potts recomienda fijar datos y feature function para comparar solo arquitecturas de modelo, así se sabe qué causó la diferencia. |
| [08:25](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=505s) | **Comparación con Wilcoxon en la base de código** | La función sst_compare_models corre diez trials por modelo con 70% de train y macro F1, y el test evalúa si las medias de los puntajes difieren significativamente. |
| [09:28](https://www.youtube.com/watch?v=sO3gWU7y9Ws&t=568s) | **McNemar como alternativa cuando Wilcoxon es costoso** | Se explica que McNemar (utils.mcnemar) necesita solo las etiquetas gold y las predicciones de cada modelo, y se usa cuando los experimentos son muy caros. |

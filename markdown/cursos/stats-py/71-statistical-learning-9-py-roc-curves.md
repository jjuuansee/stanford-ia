# Statistical Learning: 9.Py ROC Curves

**STATS-PY — Statistical Learning with Python** · Clase 71 de 108 · 4 min · [Ver en YouTube](https://www.youtube.com/watch?v=1fmHMmoa47g)

## Resumen

La clase presenta las curvas ROC (receiver operator characteristic) como forma de resumir el desempeño de un clasificador binario según el umbral de probabilidad. Se muestra cómo generarlas con ROCCurveDisplay.from_estimator de scikit-learn sobre un SVM ajustado, y cómo comparar la curva y el AUC en datos de entrenamiento y de prueba.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Curva ROC, Umbral de probabilidad, Tasa de verdaderos positivos (TPR), Tasa de falsos positivos (FPR), AUC (área bajo la curva), Clasificación binaria, ROCCurveDisplay.from_estimator, Support vector machine (SVM), Evaluación en train vs test, Parámetro axis para superponer gráficos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1fmHMmoa47g) | **Introducción a las curvas ROC y sus umbrales** | Se explica que la curva ROC resume la accuracy de un clasificador que predice probabilidades al variar el umbral, y que es útil sobre todo en problemas binarios. |
| [00:31](https://www.youtube.com/watch?v=1fmHMmoa47g&t=31s) | **Uso de ROCCurveDisplay.from_estimator** | Se presenta la función de scikit-learn que recibe un estimador y barre el umbral para trazar la curva a partir de sus probabilidades. |
| [01:31](https://www.youtube.com/watch?v=1fmHMmoa47g&t=91s) | **Lectura de la curva ROC y del AUC** | Se interpreta el eje de TPR contra FPR, por qué una buena curva está arriba a la izquierda, y el AUC (cerca de 99% en train, con 50% como azar). |
| [02:35](https://www.youtube.com/watch?v=1fmHMmoa47g&t=155s) | **Planteo de comparación entre train y test** | Se aclara que el foco está en la diferencia entre entrenamiento y prueba, y se ajusta una nueva SVM flexible sobre los datos de entrenamiento. |
| [03:37](https://www.youtube.com/watch?v=1fmHMmoa47g&t=217s) | **Superponer curvas de train y test con axis** | Se muestra cómo usar el argumento axis para dibujar la curva de test sobre el mismo gráfico, y cómo esa idea se repite en funciones de scikit-learn y Pandas. |
| [04:08](https://www.youtube.com/watch?v=1fmHMmoa47g&t=248s) | **Resultados del SVM ajustado en train y test** | Se compara la curva roja (train) con la azul (test): el test rinde algo peor, con un AUC de alrededor de 90%, y se cierra la clase anunciando el ejercicio offline de SVM multiclase del lab. |

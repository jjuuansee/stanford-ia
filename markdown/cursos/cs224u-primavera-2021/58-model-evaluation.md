# Model Evaluation

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 58 de 63 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=TxTblROT9lY)

## Resumen

Christopher Potts presenta la quinta parte de su serie sobre métodos y métricas, dedicada a la evaluación de modelos. Cubre la importancia de los baselines, la optimización de hiperparámetros y sus costos, la comparación de clasificadores con pruebas estadísticas, y dos problemas de los modelos de deep learning: la falta de convergencia y el efecto de la inicialización aleatoria.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** baselines, baseline aleatorio (DummyClassifier), hypothesis-only baseline, optimización de hiperparámetros, cross-validation, conjunto de test (no tocarlo para tunear), Wilcoxon signed-rank test, McNemar's test, early stopping, curvas de aprendizaje, inicialización aleatoria y semilla, búsqueda aleatoria y HalvingGridSearch

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=TxTblROT9lY) | **Introducción y temario de la clase** | Potts presenta el overview: baselines, hiperparámetros, comparación de clasificadores, convergencia e inicialización aleatoria. |
| [00:37](https://www.youtube.com/watch?v=TxTblROT9lY&t=37s) | **Por qué los baselines son fundamentales** | Los números de evaluación no tienen sentido aislados, y los baselines humanos y aleatorios sirven para contextualizar un resultado como 0.95 o 0.6 F1. |
| [02:41](https://www.youtube.com/watch?v=TxTblROT9lY&t=161s) | **Baselines aleatorios y específicos de tarea** | Se recomienda usar DummyClassifier y DummyRegressor de scikit-learn y, en NLI y Story Cloze, comparar contra baselines que solo miran la hipótesis o los finales. |
| [04:45](https://www.youtube.com/watch?v=TxTblROT9lY&t=285s) | **Motivaciones para la optimización de hiperparámetros** | Se explica por qué hay que buscar buenos hiperparámetros para cada modelo (comparaciones justas y comprensión de la estabilidad) y la regla de tunear solo con train y dev, nunca con test. |
| [06:51](https://www.youtube.com/watch?v=TxTblROT9lY&t=411s) | **Búsqueda exhaustiva y su costo prohibitivo** | Con grid search y cross-validation, el número de experimentos crece combinatoriamente, y con modelos grandes el costo en GPU hours vuelve inviable el enfoque ideal. |
| [08:58](https://www.youtube.com/watch?v=TxTblROT9lY&t=538s) | **Compromisos prácticos para reducir el costo** | Se listan alternativas como búsqueda aleatoria, usar pocas épocas o subconjuntos de datos, fijar hiperparámetros por heurística, usar un solo split o adoptar configuraciones de otros autores. |
| [11:38](https://www.youtube.com/watch?v=TxTblROT9lY&t=698s) | **Herramientas de búsqueda de hiperparámetros** | Se comparan GridSearchCV, RandomizedSearch y HalvingGridSearch de scikit-learn, y se menciona scikit-optimize para búsqueda basada en modelos. |
| [12:09](https://www.youtube.com/watch?v=TxTblROT9lY&t=729s) | **Comparación estadística de clasificadores** | Se distingue entre diferencias prácticas y diferencias estadísticas, usando intervalos de confianza y Wilcoxon con 10 a 20 corridas, o McNemar cuando solo se puede correr un experimento. |
| [13:42](https://www.youtube.com/watch?v=TxTblROT9lY&t=822s) | **Modelos sin convergencia y early stopping** | Las redes neuronales rara vez convergen y su test depende de la corrida, por lo que conviene evaluar en el dev set durante el entrenamiento y usar el parámetro early_stopping. |
| [16:22](https://www.youtube.com/watch?v=TxTblROT9lY&t=982s) | **Reportar curvas de aprendizaje en lugar de un número** | Un solo número resume mal a modelos potentes; conviene mostrar curvas de aprendizaje con intervalos de confianza y desgloses por categoría. |
| [17:58](https://www.youtube.com/watch?v=TxTblROT9lY&t=1078s) | **Inicialización aleatoria como hiperparámetro oculto** | Distintas semillas pueden cambiar significativamente los resultados en NER y en el XOR del notebook, por lo que la inicialización debería tratarse como un hiperparámetro más. |

# Homework 2: Sentiment Analysis

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 11 de 63 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=e5zRhwc-SqI)

## Resumen

Presentación de la tarea 2 del curso CS224U: análisis de sentimiento supervisado ternario (positivo, negativo, neutral) con un enfoque cross-domain, entrenando con SST y evaluando también con reseñas de restaurantes. Se recorre el notebook con baselines de regresión logística y RNN, análisis de errores, las preguntas de la tarea y las reglas del bakeoff, incluida la prohibición de usar las etiquetas del test de SST durante el desarrollo.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** análisis de sentimiento ternario, cross-domain transfer, Stanford Sentiment Treebank (SST), reseñas de restaurantes, baseline softmax / regresión logística, RNN classifier, análisis de errores, macro F1, bakeoff y pick score, predict_one, distribución de etiquetas desbalanceada, BERT y token [CLS]

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=e5zRhwc-SqI) | **Introducción a la tarea y al experimento cross-domain** | Se presenta la tarea de análisis de sentimiento supervisado como experimento de transferencia entre dominios y el plan del notebook. |
| [00:35](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=35s) | **Datasets, clasificación ternaria y bakeoff** | Se explican las dos fuentes de datos (SST y reseñas de restaurantes) y que el bakeoff evalúa sobre ambos con una métrica combinada. |
| [01:05](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=65s) | **Reglas de uso del test set de SST** | Se remarca que los datos de test de SST son públicos pero no pueden usarse en desarrollo, por integridad científica. |
| [02:06](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=126s) | **Objetivos formativos y error analysis** | Se describe el ciclo de desarrollo de sistemas (feature functions, arquitecturas, hiperparámetros, tests estadísticos) y la utilidad del análisis de errores. |
| [02:37](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=157s) | **Módulo sst.py y contrato predict_one** | Se explica el módulo sst.py del código del curso, que es opcional, y que el único requisito es un método predict_one que mapee texto a predicción. |
| [03:10](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=190s) | **Dataset de entrenamiento SST y opciones del lector** | Se carga el train set de SST (unos 8.500 ejemplos) y se discuten opciones como eliminar duplicados y entrenar con todos los subárboles. |
| [04:12](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=252s) | **Datos externos de restaurantes y cambio de etiquetas** | Se propone incorporar el dataset de reseñas de restaurantes para entrenamiento, dado que sus protocolos de etiquetado difieren de los de SST. |
| [04:46](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=286s) | **Dev sets y distribución desbalanceada de etiquetas** | Se muestran los dev sets, sus campos y la distribución sesgada: muchos neutros, más positivos que negativos. |
| [05:48](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=348s) | **Baseline softmax con conteo de tokens** | Se arma un baseline de regresión logística sobre conteos de tokens separados por espacios y se muestra el reporte de clasificación por dataset. |
| [06:50](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=410s) | **Baseline RNN y la opción vectorized=False** | Se introduce un RNNClassifier que recibe secuencias de tokens y se explica por qué hay que poner vectorized=False; el entrenamiento tarda por el CPU y corta tras 49 epochs. |
| [08:24](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=504s) | **Análisis de errores del RNN frente al softmax** | Se usan las funciones de find_errors para filtrar casos donde el softmax acierta y el RNN falla, como ejemplo de análisis comparativo. |
| [09:00](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=540s) | **Pregunta 1: diferencias de tokenización entre datasets** | Se pide implementar get_token_counts para hacer visibles las diferencias de tokenización entre SST y las reseñas de restaurantes. |
| [09:57](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=597s) | **Pregunta 2: sumar datos de restaurantes al entrenamiento** | Se plantea agregar una parte del dev de reseñas de restaurantes al entrenamiento para medir su efecto en el problema cross-domain. |
| [10:57](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=657s) | **Pregunta 3: promedio de vectores con clasificador neuronal** | Se propone reemplazar la regresión logística del baseline de promedio de embeddings por una red neuronal shallow y explorar hiperparámetros. |
| [11:29](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=689s) | **Pregunta 4: encoding con BERT** | Se pide implementar una feature function que use la representación del token [CLS] de BERT como resumen del ejemplo, para luego usarla con un clasificador o fine-tuning. |
| [12:30](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=750s) | **Sistema original y reporte del pick score** | Se explica que el sistema propio es libre salvo por no usar las etiquetas del test de SST, y que hay que documentar el pick score en dev. |
| [13:03](https://www.youtube.com/watch?v=e5zRhwc-SqI&t=783s) | **Bakeoff: predict_one, archivo de salida y Gradescope** | Se muestra cómo aplicar predict_one a los test sets sin etiquetas, generar el archivo de salida y subirlo al autograder de Gradescope. |

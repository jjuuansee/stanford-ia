# Artificial Intelligence & Machine Learning 12 - Best Practices

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 15 de 60 · 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=ouvGV2YZEEM)

## Resumen

El video es una charla sobre la práctica empírica de machine learning: cómo elegir hiperparámetros sin tocar el test set, usando un validation set. Lo ilustra con un ejemplo de reconocimiento de entidades nombradas (NER), donde se itera sobre features hasta bajar el error de 70% a 4%. Cierra con buenas prácticas como empezar simple, loguear todo, repetir experimentos con distintas seeds y reportar más de una métrica.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** hiperparámetros, validation set, test set, overfitting, feature extractor, feature templates, sparse feature vector, error analysis, sanity check, learning rate y batch size, random seeds, data hygiene

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ouvGV2YZEEM) | **Decisiones de diseño e hiperparámetros** | Se repasan las tres decisiones de diseño de un algoritmo de ML (hipótesis, objetivo y optimización) y el amplio espacio de hiperparámetros que implican. |
| [02:14](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=134s) | **Por qué no elegir hiperparámetros con train o test** | Se explica que minimizar el training error o el test error para elegir hiperparámetros es un mal criterio, porque el primero lleva a overfitting y el segundo contamina el test set. |
| [03:15](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=195s) | **Validation set para optimizar hiperparámetros** | Se propone separar un validation set del training set para entrenar con cada configuración y elegir la que minimiza el error de validación, dejando el test set aislado. |
| [04:20](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=260s) | **Ciclo típico de desarrollo de un modelo** | Se describe el flujo de trabajo: dividir los datos, mirar train y validation para entender el problema, iterar sobre el modelo con chequeos de error y predicciones, y recién al final evaluar el test set. |
| [05:58](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=358s) | **Presentación del problema de NER y su código** | Se presenta la tarea de detectar si una entidad es una persona usando contexto izquierdo y derecho, y se recorre el archivo ner.py con los datos de entrenamiento y validación. |
| [08:04](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=484s) | **Feature extractor vacío y feature de identidad** | Se parte de un feature extractor sin features (72% de error) y se agrega una feature binaria por identidad de la entidad, bajando el error a 19%. |
| [10:39](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=639s) | **Análisis de errores y pesos de las features** | Se usan los pesos y el archivo de error analysis para entender por qué el modelo falla con entidades nunca vistas en entrenamiento. |
| [13:20](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=800s) | **Features de contexto izquierdo y derecho** | Se agregan feature templates con la palabra de la izquierda y la de la derecha, bajando el error a 11% y validando con los pesos que tienen sentido lingüístico. |
| [15:29](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=929s) | **Features de palabras, prefijos y sufijos** | Se descompone la entidad en palabras contenidas, prefijos y sufijos de cuatro caracteres para generalizar a entidades no vistas, llegando a 4% de error en validación. |
| [17:36](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=1056s) | **Evaluación final en el test set** | Se lee el test set y se evalúa el predictor una sola vez; el resultado queda levemente mejor que en validación, con 4% de error. |
| [18:41](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=1121s) | **Empezar simple y sanity check de overfitting** | Se recomienda arrancar con un modelo baseline y datos chicos, y verificar que el pipeline funciona intentando sobreajustar unos pocos ejemplos hasta llevar el training error a cero. |
| [20:11](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=1211s) | **Logging y organización de experimentos** | Se aconseja registrar métricas, hiperparámetros, estadísticas del dataset y predicciones, y guardar cada corrida en su propia carpeta para poder reconstruir qué se hizo. |
| [21:48](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=1308s) | **Reporte con múltiples seeds y métricas** | Se recomienda repetir los experimentos con distintas random seeds, reportar media y desvío, y mirar más de una métrica, incluyendo errores por subpoblaciones. |
| [22:48](https://www.youtube.com/watch?v=ouvGV2YZEEM&t=1368s) | **Resumen de buenas prácticas y cierre** | Se resumen la higiene de datos, separar y no mirar el test set, empezar simple y practicar experimentos para desarrollar intuición sobre qué hiperparámetros importan. |

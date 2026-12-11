# Lecture 12 – Evaluation Methods

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 12 de 15 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=3UGti9Ju5j8)

## Resumen

La clase arranca con el reporte del Bake-off 4 de inferencia léxica a nivel de palabras, donde se comentan los resultados, las métricas y las soluciones ganadoras. Después presenta el nuevo Experimental Protocol del proyecto y recorre buenas prácticas de evaluación: splits de datos, cross-validation, baselines, búsqueda de hiperparámetros y tests estadísticos para comparar clasificadores.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Macro F1 con datos desbalanceados, Transfer learning con BERT, Oversampling y weighted loss, Train/dev/test split, Cross-validation (random splits y K-fold), Stratified splits, Baselines y dummy classifier, Búsqueda de hiperparámetros (grid, random y guided search), Intervalos de confianza y bootstrapping, Test de Wilcoxon signed-rank, Test de McNemar, Experimental Protocol

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3UGti9Ju5j8) | **Bake-off 4: tarea de inferencia léxica y métrica** | Se presenta la tarea de word-level NLI con clasificación binaria, el split disjunto y el desbalance del test, que justifica usar Macro F1. |
| [02:11](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=131s) | **Soluciones ganadoras del Bake-off y errores comunes** | Se describen los dos mejores modelos (BERT con oversampling e InferSent con weighted loss) y se comentan los enfoques que peor funcionaron. |
| [04:20](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=260s) | **Comentarios sobre el equipo ganador y anticipo de BERT** | Se destaca que el mismo equipo ganó dos Bake-offs y se anticipa que la próxima clase verá BERT, ELMo y el Transformer. |
| [05:23](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=323s) | **Experimental Protocol: propósito y formato** | Se explica que el protocolo reemplaza al milestone y funciona como rúbrica, con el objetivo de que el equipo trabaje de forma incremental y con evaluación cuantitativa. |
| [06:57](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=417s) | **Hipótesis y descripción de datos en el protocolo** | Se piden hipótesis explícitas, con ejemplos funcionales y sociales, y una descripción detallada de los datasets según su tamaño y estructura. |
| [09:40](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=580s) | **Métricas y modelos en el protocolo** | Se discute cómo justificar la elección de métricas (Macro F1, perplexity) y se pide describir los modelos propios y los baselines. |
| [11:46](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=706s) | **Baselines, contexto de números y razonamiento general** | Se argumenta que ningún número tiene sentido aislado, se proponen baselines de complejidad creciente y se pide explicar cómo los datos y modelos sostienen la hipótesis. |
| [14:26](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=866s) | **Progreso, obstáculos, referencias y longitud del protocolo** | Se pide informar avances, bloqueos y bibliografía, y se aclara que la longitud del documento no es un criterio de evaluación. |
| [15:58](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=958s) | **Plan de la semana y notebooks de métodos y métricas** | Se presentan los dos notebooks de la semana y la charla del miércoles sobre cómo ir más allá de las métricas tradicionales en NLP. |
| [17:29](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=1049s) | **Criterios de evaluación de proyectos** | Se aclara que los proyectos se evalúan por la adecuación de métricas, la solidez de métodos y la honestidad sobre limitaciones, no por qué tan buenos son los resultados. |
| [20:08](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=1208s) | **Train/dev/test split y su supuesto de distribución** | Se cuestiona la práctica del split estándar por suponer que el test viene de la misma distribución, y se menciona MultiNLI con géneros no vistos. |
| [23:53](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=1433s) | **Uso del test set y honor system** | Se explica por qué no conviene mirar el test durante el desarrollo, se propone hacer el análisis de errores en dev y se mencionan test sets held-out como Kaggle. |
| [27:06](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=1626s) | **Splits fijos y comparaciones con splits distintos** | Se discuten los beneficios de los splits fijos y cómo reportar comparaciones informales cuando no se pueden reproducir los mismos splits. |
| [31:59](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=1919s) | **Cross-validation: random splits y K-fold** | Se comparan random splits y K-fold, sus ventajas y desventajas en cuanto a garantías de uso de los datos y tamaño de train/test, y cómo implementarlos con scikit-learn. |
| [40:20](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=2420s) | **Cross-validation en desarrollo y evaluación final en test** | Se aclara que la cross-validation sirve sobre todo para desarrollo, mientras que el test final se usa una sola vez, y se discute la proporción train/test habitual. |
| [42:25](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=2545s) | **Evaluación en academia frente a industria** | Se comparan los incentivos de academia e industria al evaluar un sistema y por qué la industria suele hacer pruebas más conservadoras. |
| [46:12](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=2772s) | **Baselines: contexto y baselines específicos de la tarea** | Se explica por qué un número aislado no dice nada, se muestran usos de baselines para ilustrar propiedades del problema y se discuten baselines de tarea como el hypothesis-only en NLI. |
| [53:45](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=3225s) | **Hiperparámetros: definición y búsqueda ideal** | Se distinguen parámetros de hiperparámetros, se justifica la búsqueda justa para cada modelo y se muestra el costo del grid completo con cross-validation. |
| [59:01](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=3541s) | **Costos del grid search y estrategias pragmáticas** | Se presentan alternativas como random y guided sampling, búsqueda con pocas épocas, sobre subconjuntos, heurística, o usar hiperparámetros de otros papers. |
| [1:08:42](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=4122s) | **¿Hace falta justificar la búsqueda de hiperparámetros?** | Se discute si alcanza con reportar que el modelo gana y por qué la sensibilidad a hiperparámetros aporta conocimiento sobre el modelo y su transferencia. |
| [1:11:16](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=4276s) | **Comparación de clasificadores: diferencias prácticas y varianza** | Se distingue significancia práctica de estadística, se presentan intervalos de confianza y bootstrapping para medir la variación entre corridas. |
| [1:14:58](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=4498s) | **Tests estadísticos: Wilcoxon y McNemar** | Se explica el test de Wilcoxon signed-rank como opción preferida y McNemar como alternativa cuando no hay suficientes corridas, con sus advertencias. |
| [1:18:08](https://www.youtube.com/watch?v=3UGti9Ju5j8&t=4688s) | **Cierre y anticipo de la próxima clase** | Se anticipa que la próxima clase tratará temas de la era del deep learning, como métricas más allá de las tradicionales. |

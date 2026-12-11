# Evaluation

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 46 de 63 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=JIBcv-grQIc)

## Resumen

Bill MacCartney explica cómo medir el éxito en un problema de extracción de relaciones antes de construir modelos, usando una idea parecida al test-driven development. Presenta la división de los datos en splits sin solapamiento de entidades y las métricas de precision, recall y F-measure, con micro y macro averaging. Termina definiendo la figura de mérito del curso: el macro-averaged F0.5.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** test-driven development aplicado a ML, evaluación cuantitativa como guía de desarrollo, split tiny, train, dev y test ciego, data leakage por entidades compartidas, build_splits, accuracy con distribuciones desbalanceadas, precision y recall, F1 como media armónica, F-measure con parámetro beta, micro-averaging vs macro-averaging, figura de mérito, macro-averaged F0.5

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JIBcv-grQIc) | **Evaluación antes de modelar: TDD en ML** | Se plantea que conviene definir un dataset, una métrica y un harness de evaluación antes de construir modelos, como en test-driven development. |
| [01:40](https://www.youtube.com/watch?v=JIBcv-grQIc&t=100s) | **Splits tiny, train, dev y test ciego** | Se describen los distintos splits del dataset: uno tiny del 1 por ciento para depurar, train del 74 por ciento, dev del 25 por ciento y un test ciego para el bake-off. |
| [03:16](https://www.youtube.com/watch?v=JIBcv-grQIc&t=196s) | **Separar entidades entre splits para evitar fugas** | Se explica por qué idealmente cada split debería tener entidades propias para no filtrar información de entrenamiento al test, y por qué en la práctica es difícil lograrlo. |
| [04:49](https://www.youtube.com/watch?v=JIBcv-grQIc&t=289s) | **Uso de build_splits del código del curso** | Se presenta el método build_splits, que recibe nombres de splits, proporciones y una semilla, y devuelve datasets con corpus y KB para cada split. |
| [05:21](https://www.youtube.com/watch?v=JIBcv-grQIc&t=321s) | **Por qué accuracy no alcanza: precision y recall** | Con un ejemplo de 100 instancias desbalanceadas se muestra que accuracy engaña y se definen precision y recall como métricas más informativas. |
| [06:56](https://www.youtube.com/watch?v=JIBcv-grQIc&t=416s) | **F1 y F-measure con beta para priorizar precision** | Se introduce la media armónica de precision y recall, su generalización con beta, y se justifica usar F0.5 en extracción de relaciones porque agregar triples inválidos al KB es más dañino. |
| [09:05](https://www.youtube.com/watch?v=JIBcv-grQIc&t=545s) | **Micro-averaging vs macro-averaging por relación** | Con un ejemplo artificial de tres relaciones se compara cómo micro-averaging pondera según la cantidad de instancias y macro-averaging da el mismo peso a cada relación. |
| [10:44](https://www.youtube.com/watch?v=JIBcv-grQIc&t=644s) | **Figura de mérito: macro-averaged F0.5** | Se elige el macro-averaged F0.5 como métrica principal para guiar la mejora iterativa, reportando además otras métricas. |

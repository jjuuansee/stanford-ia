# Adversarial Training (and Testing)

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 51 de 63 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=mnKQHwfp384)

## Resumen

La clase presenta el entrenamiento y la evaluación adversarial en NLP, con dos enfoques de creación de datasets: filtrado adversarial automático (SWAG y HellaSWAG) y creación con humanos en el loop (Adversarial NLI y Dynabench). También discute si el adversarial training realmente mejora la robustez de los modelos, con evidencia mixta.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** adversarial training, adversarial testing, adversarial filtering, SWAG, HellaSWAG, generador y filtro de distractores, human-in-the-loop, Adversarial NLI, Dynabench, benchmarks que saturan, robustez ante variantes sintácticas, inoculation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mnKQHwfp384) | **Introducción a adversarial training y testing** | Se presenta la parte 3 de la serie sobre métodos de análisis en NLP y el contexto de la evaluación conductual con datasets adversariales. |
| [00:35](https://www.youtube.com/watch?v=mnKQHwfp384&t=35s) | **SWAG: tarea de continuación de oraciones** | Se explica el formato de SWAG, donde el sistema debe elegir la continuación correcta entre distractores dado un contexto, y sus fuentes de datos. |
| [01:08](https://www.youtube.com/watch?v=mnKQHwfp384&t=68s) | **Adversarial filtering con generador y filtro** | Un LSTM genera distractores y un modelo filtro descarta los ejemplos que resuelve bien, reentrenándolo iterativamente para armar un dataset más difícil. |
| [02:43](https://www.youtube.com/watch?v=mnKQHwfp384&t=163s) | **Caída de accuracy con el filtrado iterativo** | Se muestra cómo la accuracy de los modelos baja hasta cerca de 10% tras muchas iteraciones de filtrado, usando ensembles de filtros. |
| [03:46](https://www.youtube.com/watch?v=mnKQHwfp384&t=226s) | **BERT resuelve SWAG casi por completo** | El paper original de BERT logra más de 86% en SWAG, lo que muestra que el dataset quedó superado mucho antes de lo esperado. |
| [04:17](https://www.youtube.com/watch?v=mnKQHwfp384&t=257s) | **HellaSWAG con filtros y generadores más potentes** | HellaSWAG repite el filtrado adversarial con modelos basados en transformers más fuertes, y BERT Large baja a cerca de 50%. |
| [05:19](https://www.youtube.com/watch?v=mnKQHwfp384&t=319s) | **Motivación de Adversarial NLI** | ANLI responde a que modelos como los entrenados en SNLI y MultiNLI logran buenos números pero son vulnerables a adversarios simples. |
| [05:49](https://www.youtube.com/watch?v=mnKQHwfp384&t=349s) | **Ciclo de anotación humano-modelo en ANLI** | El anotador escribe hipótesis para una etiqueta NLI objetivo hasta engañar al modelo, y luego otros anotadores validan el ejemplo. |
| [06:52](https://www.youtube.com/watch?v=mnKQHwfp384&t=412s) | **Ejemplos, rationales y resultados de ANLI** | Se muestran la complejidad de los ejemplos, las justificaciones escritas por los anotadores y los bajos resultados de modelos fuertes en las rondas de ANLI. |
| [07:55](https://www.youtube.com/watch?v=mnKQHwfp384&t=475s) | **Benchmarks que co-evolucionan con los modelos** | Se plantea la visión de benchmarks en movimiento que se actualizan con los mejores modelos, en lugar de benchmarks estáticos que saturan. |
| [08:59](https://www.youtube.com/watch?v=mnKQHwfp384&t=539s) | **Dynabench y datasets disponibles** | Se presenta Dynabench como plataforma abierta para crear datasets con modelos y humanos en el loop, con cuatro datasets disponibles. |
| [09:30](https://www.youtube.com/watch?v=mnKQHwfp384&t=570s) | **¿Mejora el adversarial training a los sistemas?** | Se plantea el riesgo de que datasets cada vez más difíciles degraden el rendimiento en el mundo real y se pregunta si el entrenamiento adversarial ayuda. |
| [10:33](https://www.youtube.com/watch?v=mnKQHwfp384&t=633s) | **Evidencia mixta sobre robustez y cierre** | Se comparan resultados de Jia y Liang y otros trabajos, donde el fine-tuning con ejemplos adversariales ayuda en algunos casos, y se cierra con la necesidad de más datasets. |

# ELECTRA

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 24 de 63 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=6NSRLEiqsoE)

## Resumen

Christopher Potts presenta ELECTRA, un modelo de preentrenamiento que reemplaza el MASK de BERT por una detección de tokens reemplazados, de modo que el discriminador predice sobre todos los tokens de entrada. Explica las relaciones de tamaño entre generador y discriminador, los resultados de eficiencia de cómputo en GLUE, las variantes del objetivo y los modelos liberados (base, large y small).

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Replaced token detection, Generador y discriminador, Objetivo MLM de BERT, Mismatch entre preentrenamiento y fine-tuning, Compartición de parámetros, Benchmark GLUE, Pre-training FLOPs, Adversarial ELECTRA, Two-stage ELECTRA, All-tokens MLM, ELECTRA small

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6NSRLEiqsoE) | **Motivación: limitaciones del objetivo MLM de BERT** | Se presenta ELECTRA y se explica que BERT usa el token MASK que nunca aparece en fine-tuning y solo predice el 15% de los tokens por batch. |
| [01:07](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=67s) | **Arquitectura generador-discriminador de ELECTRA** | Se muestra cómo el generador reemplaza tokens por muestreo y el discriminador clasifica cada token como original o reemplazado. |
| [02:08](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=128s) | **Pérdida combinada y fine-tuning solo del discriminador** | Se explica que la pérdida total suma la del generador y la del discriminador, y que al fine-tuning se usa únicamente el discriminador, que nunca vio MASK. |
| [02:38](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=158s) | **Compartición de parámetros y tamaño del generador** | Se discute que compartir parámetros entre generador y discriminador ayuda, pero que el mejor resultado aparece con un generador más chico que el discriminador. |
| [03:09](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=189s) | **Resultados en GLUE según tamaños del modelo** | Se analiza el score GLUE en función del tamaño del generador y del discriminador, mostrando que el óptimo está con el discriminador de 2 a 3 veces más grande. |
| [04:11](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=251s) | **Eficiencia de cómputo medida en pre-training FLOPs** | Se compara GLUE contra la cantidad de operaciones de preentrenamiento y se muestra que ELECTRA rinde mejor con menos cómputo que BERT. |
| [04:41](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=281s) | **Adversarial ELECTRA y Two-stage ELECTRA** | Se describen dos variantes: el generador entrenado para engañar al discriminador y el entrenamiento que empieza con BERT y luego cambia al objetivo de ELECTRA. |
| [05:12](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=312s) | **Variantes del objetivo: full ELECTRA y ELECTRA 15%** | Se contrasta predecir sobre todos los tokens de entrada con predecir solo sobre los enmascarados, como hace BERT. |
| [05:44](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=344s) | **Variantes del generador: Replace MLM y all-tokens MLM** | Se explica el generador que solo reemplaza tokens sin MASK y la idea de aplicar la pérdida MLM a todos los tokens, tomada de ELECTRA. |
| [06:17](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=377s) | **Hallazgos principales de la comparación de variantes** | Se concluye que ELECTRA es el mejor modelo, que all-tokens MLM también rinde bien y que hacer más predicciones por batch es la intuición que se confirma. |
| [06:48](https://www.youtube.com/watch?v=6NSRLEiqsoE&t=408s) | **Modelos liberados: base, large y small** | Se presentan los checkpoints ELECTRA base, large y small, y se destaca que el small está pensado para entrenarse en una sola GPU. |

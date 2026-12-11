# Contextual Word Representations, Part 7: ELECTRA

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 10 de 50 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=QFMBRk26AjU)

## Resumen

El video presenta ELECTRA, un modelo que mejora a BERT en eficiencia de datos y en la mezcla entre preentrenamiento y fine-tuning. Su idea central es un generador pequeño que reemplaza tokens y un discriminador que detecta cuáles fueron reemplazados, con aprendizaje sobre todos los tokens. El profesor repasa los estudios de diseño del paper (tamaño del generador, eficiencia de cómputo y variantes de predicción) y los resultados en GLUE.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** ELECTRA, BERT y límites del MLM, Masked language modeling (MLM), Generador (small BERT-like), Discriminador: detección de tokens reemplazados, x_corrupt, Tamaño del generador (curva en U), Pre-train FLOPs, Adversarial ELECTRA, Eficiencia de datos, Benchmark GLUE, Modelos small, base y large

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=QFMBRk26AjU) | **Motivación: límites de BERT que ELECTRA busca resolver** | Se recuerdan los límites de BERT (desajuste entre preentrenamiento y fine-tuning por el token [MASK] y el uso de solo ~15% de tokens en el MLM), que ELECTRA intenta atacar. |
| [01:06](https://www.youtube.com/watch?v=QFMBRk26AjU&t=66s) | **Generador y discriminador: detección de tokens reemplazados** | Se explica la arquitectura: el generador produce x_corrupt reemplazando tokens por muestreo, y el discriminador predice cuáles son originales y cuáles fueron reemplazados, entrenados en conjunto. |
| [02:44](https://www.youtube.com/watch?v=QFMBRk26AjU&t=164s) | **Tamaño del generador y relación con el discriminador** | Se muestra con evidencia del paper que compartir parámetros ayuda, pero el mejor rendimiento aparece con un generador pequeño, en una curva en U para distintos tamaños del discriminador. |
| [04:17](https://www.youtube.com/watch?v=QFMBRk26AjU&t=257s) | **Eficiencia de cómputo frente a alternativas** | Se compara ELECTRA con adversarial ELECTRA y con BERT con cambio a ELECTRA a mitad de entrenamiento, mostrando que ELECTRA es el mejor para cualquier presupuesto de FLOPs. |
| [05:21](https://www.youtube.com/watch?v=QFMBRk26AjU&t=321s) | **Variantes de qué tokens predecir (ablaciones)** | Se describen las variantes ELECTRA 15%, replace MLM y all-tokens MLM, que cambian sobre qué posiciones se hacen predicciones en el discriminador o en el MLM. |
| [06:24](https://www.youtube.com/watch?v=QFMBRk26AjU&t=384s) | **Resultados de las variantes en GLUE** | Se resume que all-tokens MLM y replace MLM quedan cerca de ELECTRA, que hacer más predicciones mejora el resultado incluso con arquitectura BERT, y que BERT original queda último. |
| [06:56](https://www.youtube.com/watch?v=QFMBRk26AjU&t=416s) | **Modelos liberados: small, base y large** | Se presentan los tres modelos publicados por el equipo, donde base y large son comparables a BERT y small está pensado para entrenarse en una sola GPU. |
| [07:29](https://www.youtube.com/watch?v=QFMBRk26AjU&t=449s) | **Cierre: énfasis en eficiencia de cómputo** | Se cierra señalando que la eficiencia de cómputo es un ingrediente cada vez más importante en la investigación de este campo. |

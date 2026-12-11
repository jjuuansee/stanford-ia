# Contextual Word Representations, Part 8: Seq2seq Architectures

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 11 de 50 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=ymKWRZgHwPc)

## Resumen

El video introduce las arquitecturas seq2seq: primero repasa tareas como traducción, resumen, QA y parsing semántico, y su relación con el paso de RNNs con atención a los transformers. Después compara variantes encoder-decoder, de language model y mixtas, y presenta T5 y BART como dos modelos preentrenados encoder-decoder muy usados.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** seq2seq, encoder-decoder, traducción automática, RNN con atención, transformers, máscara causal, language model, T5, task prefixes, FLAN-T5, BART, denoising (corrupción y reconstrucción), text infilling, sentence shuffling, fine-tuning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ymKWRZgHwPc) | **Tareas seq2seq y el marco encoder-decoder** | Se enumeran tareas con estructura secuencia-a-secuencia como traducción, resumen, QA, diálogo, semantic parsing y code generation, y se generaliza al marco encoder-decoder para otras modalidades. |
| [01:37](https://www.youtube.com/watch?v=ymKWRZgHwPc&t=97s) | **De RNNs con atención a transformers** | Se repasa cómo los modelos seq2seq basados en RNN incorporaron mecanismos de atención y cómo el paper del transformer dejó de lado la recurrencia para usar atención como mecanismo principal. |
| [02:43](https://www.youtube.com/watch?v=ymKWRZgHwPc&t=163s) | **Variantes arquitectónicas seq2seq con transformers** | Se comparan encoder-decoder, un language model con máscara causal y una variante con atención completa en el encoder y máscara en el decoder, según el esquema del paper de T5. |
| [04:19](https://www.youtube.com/watch?v=ymKWRZgHwPc&t=259s) | **T5: task prefixes y modelos disponibles** | Se presenta T5 como encoder-decoder multitarea, cuyos task prefixes expresan cada tarea en lenguaje natural, y se mencionan los tamaños de los modelos publicados y FLAN-T5 como variante instruction-tuned. |
| [06:27](https://www.youtube.com/watch?v=ymKWRZgHwPc&t=387s) | **BART: arquitectura y preentrenamiento por corrupción** | Se describe BART como un encoder tipo BERT con un decoder tipo GPT, preentrenado para reconstruir secuencias corrompidas mediante text infilling, sentence shuffling, token masking, token deletion y document rotation. |
| [07:32](https://www.youtube.com/watch?v=ymKWRZgHwPc&t=452s) | **Fine-tuning de BART y cierre de T5 y BART** | Se explica que la corrupción queda confinada al preentrenamiento, mientras que en fine-tuning se usan entradas sin corromper para clasificación o seq2seq, y se cierra destacando ambos modelos como artefactos preentrenados útiles. |

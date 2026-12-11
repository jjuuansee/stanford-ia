# Natural Language Generation Metrics

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 56 de 63 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=l-DERqIJjCY)

## Resumen

La clase presenta los desafíos de evaluar sistemas de generación de lenguaje natural (NLG), porque una misma idea puede expresarse de muchas formas correctas. Luego revisa métricas como perplexity, word error rate y BLEU, sus propiedades y sus debilidades, y cierra con una mirada a métricas centradas en la comunicación, como el listener accuracy.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Evaluación de NLG, Múltiples referencias válidas, Perplexity, Cross-entropy loss, Token-level perplexity, Word error rate, Distancia de edición, BLEU score, Modified n-gram precision, Brevity penalty, ROUGE, METEOR y CIDEr, Listener accuracy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=l-DERqIJjCY) | **Desafíos fundamentales de evaluar generación de lenguaje** | Se explica por qué en NLG hay más de una forma efectiva de decir algo y qué se debería medir: fluidez, veracidad o efectividad comunicativa. |
| [01:06](https://www.youtube.com/watch?v=l-DERqIJjCY&t=66s) | **Perplexity: definición y cálculo** | Se define perplexity como la inversa de las probabilidades asignadas a una secuencia, normalizada por longitud con media geométrica en espacio logarítmico. |
| [02:13](https://www.youtube.com/watch?v=l-DERqIJjCY&t=133s) | **Perplexity a nivel token y de corpus** | Se muestra cómo calcular la perplexity por ejemplo individual y luego para todo el corpus usando medias geométricas. |
| [02:43](https://www.youtube.com/watch?v=l-DERqIJjCY&t=163s) | **Propiedades de perplexity y relación con cross-entropy** | Se indica que perplexity va de 1 a infinito, que equivale a exponenciar la cross-entropy y que se interpreta como qué tan probables asigna el modelo las secuencias. |
| [03:13](https://www.youtube.com/watch?v=l-DERqIJjCY&t=193s) | **Limitaciones de perplexity: vocabulario y comparaciones** | Se muestra que perplexity depende del vocabulario, por ejemplo al mapear todo a un token UNK, y que por eso es difícil comparar datasets y modelos. |
| [04:15](https://www.youtube.com/watch?v=l-DERqIJjCY&t=255s) | **Word error rate como distancia de edición** | Se define word error rate como la distancia de edición entre la secuencia real y la predicha, normalizada por la longitud de la real, y cómo escalarla a todo el corpus. |
| [04:47](https://www.youtube.com/watch?v=l-DERqIJjCY&t=287s) | **Propiedades y debilidades del word error rate** | Se explica que WER va de 0 a infinito, se parece a los F scores, usa una sola referencia y es una métrica demasiado sintáctica para captar el significado. |
| [06:22](https://www.youtube.com/watch?v=l-DERqIJjCY&t=382s) | **BLEU: precisión n-grama modificada** | Se ejemplifica la modified n-gram precision con varias referencias, tomando el máximo de apariciones de cada token en cualquier referencia y dividiendo por las apariciones en el candidato. |
| [06:54](https://www.youtube.com/watch?v=l-DERqIJjCY&t=414s) | **BLEU: brevity penalty y fórmula final** | Se describe la brevity penalty, que cumple un rol parecido al recall, y cómo BLEU multiplica esa penalización por la suma ponderada de precisiones de 1 a 4 gramas. |
| [07:56](https://www.youtube.com/watch?v=l-DERqIJjCY&t=476s) | **Propiedades y debilidades de BLEU** | Se aclara que BLEU va de 0 a 1 sin llegar nunca a 1, que correlaciona mal con juicios humanos y que es sensible al orden de los n-gramas y poco sensible al tipo de palabra, como en el ejemplo de dog y toaster. |
| [09:31](https://www.youtube.com/watch?v=l-DERqIJjCY&t=571s) | **Familia de métricas n-grama: ROUGE, METEOR y CIDEr** | Se ubican ROUGE para resumen, METEOR con alineación de stems y sinónimos y CIDEr con similitud coseno ponderada sobre vectores TF-IDF. |
| [10:34](https://www.youtube.com/watch?v=l-DERqIJjCY&t=634s) | **Métricas basadas en comunicación y listener accuracy** | Se propone evaluar según el objetivo comunicativo real, con el ejemplo de la tarea de referencias de color donde se mide la precisión del oyente en vez de la similitud de strings. |

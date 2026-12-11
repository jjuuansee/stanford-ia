# Contextual Word Representations, Part 5: BERT

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 8 de 50 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=H0Zw0_22JRg)

## Resumen

La clase presenta BERT como un uso del transformer que se entrena con masked language modeling y next sentence prediction, y explica cómo se arma su secuencia de entrada con tokens especiales. También revisa cómo se adapta a tareas con el token CLS o con pooling, las variantes de tamaño disponibles y sus limitaciones (el token MASK ausente en fine-tuning, la poca eficiencia del MLM y el supuesto de independencia entre tokens predichos), que motivan modelos posteriores como RoBERTa, ELECTRA y XLNet.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** BERT, Masked language modeling (MLM), Token CLS, Codificación posicional y de segmento, Contexto bidireccional, Next sentence prediction (IsNext/NotNext), WordPiece tokenization, Pooling sobre estados de salida, Fine-tuning, Límite de 512 tokens, Mismatch entre preentrenamiento y fine-tuning, Independencia de tokens predichos (XLNet)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=H0Zw0_22JRg) | **Introducción: BERT como uso del transformer** | Se presenta BERT como hermano de GPT y como una aplicación particular de la arquitectura transformer ya conocida. |
| [00:36](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=36s) | **Entrada de BERT: tokens CLS, segmentos y posiciones** | Se describe cómo se arma la secuencia con el token CLS, codificaciones de segmento (sent A/B) y posicionales, que se suman a los embeddings. |
| [01:37](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=97s) | **Bloques transformer y estados de salida** | Se explica que la entrada pasa por muchos bloques transformer hasta producir los estados de salida que sirven de base para las tareas posteriores. |
| [02:12](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=132s) | **Objetivo MLM: enmascarar y reconstruir tokens** | Se introduce masked language modeling, con reemplazo por token de máscara o palabra aleatoria, y la reconstrucción usando contexto bidireccional, con sólo un pequeño porcentaje de tokens enmascarados. |
| [03:48](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=228s) | **Función de pérdida MLM y el indicador de máscara** | Se analiza la pérdida MLM: el producto punto entre el embedding del token y la representación contextual, y el indicador que sólo activa el aprendizaje en los tokens enmascarados. |
| [04:49](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=289s) | **Next sentence prediction como objetivo auxiliar** | Se describe la tarea binaria IsNext/NotNext, pensada para capturar información a nivel discurso entre oraciones. |
| [05:50](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=350s) | **Fine-tuning: usar el token CLS o hacer pooling** | Se comparan dos formas de construir los parámetros de la tarea: capas densas sobre el token CLS o pooling (mean o max) sobre todos los estados de salida. |
| [06:56](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=416s) | **Tokenización WordPiece y vocabulario pequeño** | Se repasa cómo WordPiece descompone palabras en subpalabras, evitando tokens desconocidos con un vocabulario reducido. |
| [07:29](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=449s) | **Releases de BERT: de tiny a large** | Se enumeran las variantes de BERT (tiny, mini, small, medium, base y large), con sus capas, dimensiones y cantidad de parámetros, y la recomendación de usar versiones cased. |
| [09:02](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=542s) | **Límite de 512 tokens y recursos disponibles** | Se señala que los embeddings posicionales absolutos fijan la longitud máxima en 512 tokens, y se mencionan recursos como Hugging Face para encontrar variantes. |
| [09:34](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=574s) | **Limitación: mismatch entre preentrenamiento y fine-tuning** | Se discute la limitación señalada por Devlin et al.: el token MASK aparece en preentrenamiento pero nunca en fine-tuning. |
| [10:38](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=638s) | **Ineficiencia: sólo ~15% de tokens aportan señal** | Se explica que el MLM procesa toda la secuencia pero sólo recibe señal de error de los tokens enmascarados, lo que motiva ELECTRA. |
| [11:08](https://www.youtube.com/watch?v=H0Zw0_22JRg&t=668s) | **Supuesto de independencia entre tokens predichos** | Se advierte que BERT predice los tokens enmascarados de forma independiente, ignorando dependencias como en 'New York', y se anticipa cómo lo aborda XLNet. |

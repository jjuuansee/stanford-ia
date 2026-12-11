# Lecture 13 – Contextual Word Embeddings

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 13 de 22 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=S-CspeZ8FHc)

## Resumen

Lecture 13 de CS224N (Stanford, invierno 2019) recorre la evolución de las representaciones contextuales de palabras, desde TagLM y ELMo hasta ULMFiT. Termina con los transformers y BERT, mostrando cómo el preentrenamiento con fine-tuning reemplazó a los word vectors estáticos en NLP.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** contextual word embeddings, word vectors estáticos, TagLM, ELMo, ULMFiT, pre-entrenamiento no supervisado, self-attention y multi-head attention, positional encoding, masked language modeling, next sentence prediction, BERT-Base y BERT-Large, fine-tuning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=S-CspeZ8FHc) | **Anuncios: encuesta, plazos y reaction papers** | Se comentan los resultados de la encuesta de mitad de cuatro, el cambio de fecha del assignment 5 y del project milestone, y cómo deben ser los reaction papers. |
| [04:52](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=292s) | **Plan de la clase y repaso de word vectors** | Se presenta la agenda sobre representaciones contextuales y se repasa cómo los word vectors pre-entrenados revolucionaron las redes neuronales en NLP. |
| [12:19](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=739s) | **Trucos para palabras desconocidas en QA** | Se explican formas de manejar palabras fuera de vocabulario, usando vectores preentrenados y asignando vectores aleatorios únicos en lugar de un token UNK genérico. |
| [14:25](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=865s) | **Limitaciones de un vector por palabra** | Se discute cómo un único vector por palabra colapsa polisemia y distintas funciones sintácticas o de registro, lo que motiva representaciones dependientes del contexto. |
| [18:36](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=1116s) | **Estados ocultos de un LM como representaciones contextuales** | Se muestra que los estados ocultos de un LSTM de lenguaje ya son representaciones de palabras en contexto y que eso ya se usaba en question answering. |
| [20:16](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=1216s) | **TagLM: LM pre-entrenado como features para NER** | Se presenta TagLM, que entrena un LM bidireccional con datos no etiquetados y usa sus estados ocultos como features en un tagger de NER supervisado. |
| [25:20](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=1520s) | **NER, CoNLL 2003 y evolución de resultados** | Se repasa el dataset CoNLL 2003 y la historia de los sistemas de NER, desde los modelos basados en features hasta las mejoras que aportan los BiLSTM y TagLM. |
| [30:41](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=1841s) | **ELMo: LM congelado y combinación de capas** | Se explica ELMo como un LM bidireccional congelado cuyas representaciones se combinan con pesos aprendidos por capa y un factor de escala por tarea. |
| [38:45](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=2325s) | **Resultados de ELMo en múltiples tareas** | Se muestran ganancias de alrededor de 3 puntos en tareas variadas como SQuAD, NLI, role labeling, coreference y sentiment, lo que explica el entusiasmo por ELMo. |
| [41:55](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=2515s) | **ULMFiT: fine-tuning de un LM para clasificación** | Se describe ULMFiT, que preentrena un LM, lo ajusta al dominio objetivo y luego lo convierte en clasificador de texto, con mucha menos data etiquetada. |
| [47:11](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=2831s) | **Escalado: GPT-2, BERT y el debate de liberación** | Se compara el costo de cómputo de ULMFiT, GPT y BERT, y se muestra cómo GPT-2 genera texto convincente, lo que llevó a OpenAI a no liberar el modelo completo. |
| [51:27](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=3087s) | **Motivación de los transformers: eliminar la recurrencia** | Se explica que las RNN no paralelizan bien en GPU y que la atención puede reemplazar la recurrencia, como plantea el paper Attention is All You Need. |
| [55:12](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=3312s) | **Atención QKV, multi-head y bloque transformer** | Se describe la atención escalada con queries, keys y values, el multi-head attention, las conexiones residuales y la normalización de cada bloque. |
| [1:01:03](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=3663s) | **Codificación posicional, apilado y patrones de atención** | Se explica la codificación posicional para reemplazar el orden secuencial y se muestran visualizaciones de heads que capturan estructura sintáctica y correferencia. |
| [1:04:49](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=3889s) | **Motivación de BERT y masked language model** | Se explica por qué los LM unidireccionales y los BiLSTM tienen problemas para contexto bidireccional, y cómo BERT usa masked language modeling con un transformer encoder. |
| [1:10:18](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=4218s) | **Preentrenamiento de BERT: NSP, entrada y tamaños** | Se describen el objetivo de next sentence prediction, la suma de embeddings de token, posición y segmento, y las configuraciones Base y Large entrenadas en TPUs. |
| [1:14:01](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=4441s) | **Fine-tuning de BERT por tarea** | Se explica cómo se reemplaza la cabeza de preentrenamiento por una capa de predicción específica, por ejemplo para predecir el span en SQuAD o las etiquetas de NER. |
| [1:15:33](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=4533s) | **Benchmarks GLUE, NER y SQuAD** | Se comparan ELMo, GPT y BERT en GLUE, NER y SQuAD, mostrando que BERT supera al estado del arte y que el modelo grande mejora sobre el base. |
| [1:19:16](https://www.youtube.com/watch?v=S-CspeZ8FHc&t=4756s) | **BERT y la analogía con visión y ResNets** | Se plantea que NLP adopta el mismo paradigma que visión, con redes profundas preentrenadas que se ajustan a cada tarea, y se anticipa la clase de transformers del jueves. |

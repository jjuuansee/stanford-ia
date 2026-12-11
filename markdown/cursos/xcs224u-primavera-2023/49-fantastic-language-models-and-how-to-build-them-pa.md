# Fantastic Language Models and How to Build Them, Part 1

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 49 de 50 · 45 min · [Ver en YouTube](https://www.youtube.com/watch?v=4-kuJpVrr7M)

## Resumen

Clase de Stanford sobre modelos de lenguaje. Primero se explica ELECTRA, con su generador y discriminador, sus ablaciones y su eficiencia, y después las arquitecturas seq2seq (T5, BART) y distillation. Sid cierra con un repaso desde cero de cómo surgieron los transformers, desde RNN y CNN hasta self-attention y el MLP del bloque.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** ELECTRA, generador y discriminador, detección de tokens reemplazados, GLUE, ablaciones de preentrenamiento, seq2seq, encoder-decoder, T5 y BART, distillation (teacher-student), self-attention, multi-head attention, MLP en el bloque transformer

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4-kuJpVrr7M) | **ELECTRA: generador y discriminador para preentrenar** | Presenta ELECTRA como alternativa a BERT: un generador MLM corrompe la secuencia y un discriminador aprende a detectar qué tokens fueron reemplazados. |
| [04:47](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=287s) | **Discriminador como modelo preentrenado y tamaño del generador** | Aclara que para fine-tuning se usa solo el discriminador, y muestra que conviene un generador chico y compartir pesos entre ambos, con curvas de GLUE. |
| [07:26](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=446s) | **Eficiencia de cómputo y variantes de ELECTRA** | Compara ELECTRA con BERT según FLOPs de preentrenamiento y revisa la variante adversarial y la variante con BERT que pasa a discriminar. |
| [09:02](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=542s) | **Ablaciones: MASK token y objetivo sobre todos los tokens** | Analiza qué aporta cada pieza de ELECTRA: el objetivo solo sobre el 15%, el reemplazo sin token MASK y el MLM usando todos los tokens. |
| [11:07](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=667s) | **GLUE, eficiencia de datos y preguntas sobre representaciones** | Explica qué mide GLUE y qué modelos se liberaron, y propone como proyecto final estudiar si las representaciones de ELECTRA son distintas a las de BERT y RoBERTa. |
| [13:44](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=824s) | **Tareas seq2seq y de RNN con atención a transformers** | Enumera tareas seq2seq (traducción, resumen, QA, diálogo, semantic parsing, code generation) y recorre la historia desde RNN con atención hasta la atención pura. |
| [15:49](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=949s) | **Arquitecturas encoder-decoder, decoder-only y variantes intermedias** | Compara encoder-decoder, language model y la variante intermedia, y explica por qué el decoder necesita la máscara auto-regresiva. |
| [17:22](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=1042s) | **T5, FLAN y BART: preentrenamiento con corrupción** | Describe T5 con prefijos de tarea y entrenamiento multitarea, FLAN como variante más especializada, y BART que reconstruye inputs corruptos, con una pregunta sobre corrección ortográfica. |
| [20:59](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=1259s) | **Distillation: del teacher al student** | Presenta distillation como forma de hacer más con menos y repasa objetivos de menor a mayor complejidad: labels del teacher, logits y estados internos. |
| [24:04](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=1444s) | **Variantes de distillation y por qué funciona** | Cubre multi-teacher, distillation online y self-distillation, y discute por qué el student puede igualar o superar al teacher. |
| [26:37](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=1597s) | **Arquitecturas alternativas, limitaciones y tendencias actuales** | Repasa Transformer-XL, XLNet y DeBERTa, la limitación de independencia de BERT, recursos de datos de preentrenamiento y la tendencia hacia modelos auto-regresivos. |
| [29:15](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=1755s) | **Presentación de Sid y plan de la parte 1** | Sid se presenta, cita a Feynman y plantea que la parte 1 vuelve a lo básico: cómo funcionan los transformers y cómo se construyen los modelos de lenguaje. |
| [32:29](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=1949s) | **Receta de un buen modelo de lenguaje** | Propone dos ingredientes: datos masivos y baratos, y una forma simple, paralelizable y poco restrictiva de consumirlos aprovechando bien el hardware. |
| [34:34](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=2074s) | **RNN y CNN como antecedentes del transformer** | Repasa las limitaciones de las RNN para escalar y cómo las CNN con ventanas y residual connections permiten paralelismo, preparando la idea de self-attention. |
| [37:42](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=2262s) | **Self-attention y multi-head como chunking de la proyección** | Explica queries, keys y values por token, el producto QK y cómo multi-head se implementa con una sola matriz dividida en heads, con preguntas sobre chunking. |
| [42:29](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=2549s) | **MLP y no-linealidad en el bloque transformer** | Muestra que self-attention es casi lineal, agrega el MLP con factor 4 y ReLU, y lo compara con el kernel de una SVM para separar clases. |
| [45:37](https://www.youtube.com/watch?v=4-kuJpVrr7M&t=2737s) | **Cierre de la clase** | Avisa que se sigue con RLHF y el resto de la evolución de los transformers, y que las diapositivas ya están publicadas. |

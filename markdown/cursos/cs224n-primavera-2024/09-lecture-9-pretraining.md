# Lecture 9 - Pretraining

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 9 de 23 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=DGfCRXuNA2w)

## Resumen

La clase explica por qué el pretraining cambió el NLP. Primero muestra cómo tokenizar con subwords para evitar el problema del UNK, y después presenta el paradigma de preentrenar con language modeling o reconstrucción de texto y luego hacer fine-tuning. Recorre las tres familias de modelos (encoders como BERT, encoder-decoders como T5 y decoders como GPT) y cierra con in-context learning, chain-of-thought y los límites y sesgos de los modelos grandes.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Subword tokenization (BPE), Problema del token UNK, Contextual embeddings vs word2vec, Pretraining + fine-tuning, Language modeling, Masked language modeling (BERT), Span corruption (T5), Decoders y GPT, In-context learning, Chain-of-thought prompting, Parameter-efficient fine-tuning (prompt/prefix tuning, LoRA), Scaling laws (Chinchilla)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DGfCRXuNA2w) | **Bienvenida y logística del curso** | Se repasan la fecha de entrega de las project proposals y la relación entre esta clase, la de self-attention y el assignment 5. |
| [02:16](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=136s) | **Subword tokenization y el problema del vocabulario** | Se explica por qué un vocabulario finito genera UNKs y cómo el algoritmo de subwords (BPE) construye el vocabulario combinando caracteres frecuentes. |
| [14:51](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=891s) | **De word2vec al pretraining con contexto** | Se contrastan los embeddings estáticos de word2vec con representaciones contextuales, y se muestra cómo predecir texto enmascarado enseña sintaxis, semántica y sentimiento. |
| [30:06](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1806s) | **Por qué funciona pretraining más fine-tuning** | Se discute la intuición de que el fine-tuning parte de theta hat y se mantiene cerca de buenos parámetros, y por qué el texto sin etiquetar supera en escala a los datos etiquetados. |
| [35:53](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2153s) | **Encoders y masked language modeling con BERT** | Se presentan las tres familias de modelos y, dentro de los encoders, cómo BERT enmascara el 15% de los tokens y reconstruye las palabras con contexto bidireccional. |
| [44:24](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2664s) | **Next sentence prediction, benchmarks e impacto de BERT** | Se explica la tarea de next sentence prediction, por qué después resultó innecesaria, y cómo BERT superó a los modelos especializados por tarea en los benchmarks de NLP. |
| [50:09](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3009s) | **Uso del encoder en tareas downstream y límites de BERT** | Se muestra cómo reemplazar la cabeza de predicción por un clasificador lineal, cuánto cuesta BERT, por qué no sirve para generar texto y las mejoras de span masking y RoBERTa. |
| [55:21](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3321s) | **Parameter-efficient fine-tuning: prompt tuning y LoRA** | Se presentan técnicas que congelan los pesos preentrenados y entrenan pocos parámetros, como prefix/prompt tuning y las matrices de bajo rango de LoRA. |
| [58:29](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3509s) | **Encoder-decoders y span corruption con T5** | Se explica span corruption como objetivo generativo para encoder-decoders, y cómo T5 llega a responder preguntas de trivia usando conocimiento latente de su preentrenamiento. |
| [1:02:41](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3761s) | **Decoders y el modelo GPT-2** | Se describen los decoders como language models con atención causal, cómo se usan para NLI concatenando las frases y cómo GPT-2 mejora la generación de texto coherente. |
| [1:06:28](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3988s) | **GPT-3 y el aprendizaje in-context** | Se muestra cómo GPT-3 resuelve tareas como traducción o suma solo con ejemplos en el prompt, sin fine-tuning, y se discuten las capacidades emergentes y sus límites. |
| [1:10:43](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4243s) | **Escalado de modelos y costo de entrenamiento** | Se analiza la relación entre parámetros y tokens de entrenamiento, y por qué Chinchilla, con menos parámetros pero más datos, superó a GPT-3. |
| [1:11:48](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4308s) | **Chain-of-thought prompting** | Se explica cómo mostrar pasos intermedios en los ejemplos del prompt mejora la respuesta final, usando la salida del modelo como scratchpad. |
| [1:13:51](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4431s) | **Qué aprende el pretraining y sus sesgos** | Se resumen las capacidades que surgen del pretraining, como trivia, sintaxis y razonamiento, junto con los sesgos de racismo y sexismo que también aprende. |
| [1:14:53](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4493s) | **Preguntas sobre programación y GitHub Copilot** | Se responde si GPT-3 sirve para tareas de programación y se conecta con los sistemas de código basados en language modeling, como GitHub Copilot. |
| [1:15:56](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4556s) | **Continued pretraining antes del fine-tuning** | Se propone una tercera etapa de language modeling sobre el texto de la tarea sin etiquetas, antes del fine-tuning final, y se cita el paper Don't Stop Pretraining. |
| [1:17:30](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4650s) | **Tareas no vistas y cierre de la clase** | Se discute si un modelo preentrenado puede resolver tareas que no vio, combinando piezas aprendidas, y se cierra la clase con preguntas finales. |

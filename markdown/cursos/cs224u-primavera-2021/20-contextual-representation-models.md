# Contextual Representation Models

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 20 de 63 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZrmEcrmmXCg)

## Resumen

Chris Potts presenta la unidad sobre representaciones contextuales de palabras y da un panorama conceptual del tema. Explica por qué el significado de una palabra depende del contexto, cómo funcionan la atención, los word pieces y los positional encodings en Transformers como BERT, y discute los límites de costo y eficiencia de los modelos grandes junto con algunas variantes.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** representaciones contextuales, Transformer, BERT, RoBERTa, ELECTRA, atención (attention), sesgo inductivo (inductive bias), word pieces, positional encoding, fine-tuning, diminishing returns en GLUE, costo ambiental del entrenamiento

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZrmEcrmmXCg) | **Objetivos y materiales de la unidad** | Presenta el objetivo de la unidad, el notebook de fine-tuning y los materiales recomendados: el paper Attention is All You Need, The Annotated Transformer, Hugging Face, BERT, RoBERTa y ELECTRA. |
| [02:38](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=158s) | **Sentido de las palabras según el contexto** | Muestra con ejemplos (break, flat, throw, crane, any) cómo el significado de una palabra cambia según el contexto lingüístico y el conocimiento del mundo. |
| [05:44](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=344s) | **Sesgos inductivos de distintas arquitecturas** | Compara modelos con mucho sesgo (suma de embeddings) con RNN, modelos de árbol y RNN bidireccionales con atención, según cuántas decisiones se fijan de antemano. |
| [08:21](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=501s) | **Mecanismo de atención sobre estados ocultos** | Explica cómo calcular scores de atención con productos punto, normalizarlos con softmax, armar un vector de contexto y combinarlo con el estado final para clasificar. |
| [09:52](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=592s) | **Word pieces y tokenización por subpalabras** | Muestra cómo el tokenizador de BERT divide palabras en piezas, qué ventajas tiene para vocabularios chicos y palabras desconocidas, y por qué el modelo puede reconstruir su unidad conceptual. |
| [11:26](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=686s) | **Positional encoding y sensibilidad al contexto** | Explica que el embedding de entrada suma un embedding estático de palabra con un embedding posicional aprendido, de modo que la misma palabra cambia de representación según su posición. |
| [12:27](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=747s) | **Rendimientos decrecientes en benchmarks como GLUE** | Analiza con el gráfico del paper de ELECTRA cómo la mejora en GLUE se achica al pasar de BERT a modelos más grandes como RoBERTa, pese a usar miles de veces más operaciones de punto flotante. |
| [13:31](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=811s) | **Costos económicos y ambientales de modelos grandes** | Discute los costos de dinero, energía y medio ambiente de entrenar modelos cada vez más grandes y menciona el estudio sobre la huella ambiental de entrenar Transformers desde cero. |
| [14:35](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=875s) | **Reutilizar modelos preentrenados versus entrenar desde cero** | Argumenta que el costo de preentrenar se compensa en parte porque la mayoría usa modelos públicos, y que Hugging Face aumentó el acceso y reduce el costo agregado. |
| [15:06](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=906s) | **Compresión de BERT y recursos sobre BERTology** | Repasa esfuerzos para achicar BERT (reducción de dimensiones, destilación) y recomienda compendios de técnicas y el paper A Primer in BERTology sobre qué se sabe del modelo. |
| [15:38](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=938s) | **Variantes del Transformer: SBERT, GPT, XLNet, T5** | Presenta brevemente SBERT para similitud de oraciones, GPT y GPT-3 como modelos condicionales, XLNet para secuencias largas y T5 y BART para generación. |
| [16:40](https://www.youtube.com/watch?v=ZrmEcrmmXCg&t=1000s) | **Cuándo elegir BERT o RoBERTa frente a modelos generativos** | Concluye que BERT y RoBERTa son mejores para obtener buenas representaciones para fine-tuning en clasificación, mientras que los modelos condicionales sirven para generar lenguaje, y cierra señalando que hay que seguir la evolución del área. |

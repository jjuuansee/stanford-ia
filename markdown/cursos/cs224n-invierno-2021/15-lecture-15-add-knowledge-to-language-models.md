# Lecture 15 - Add Knowledge to Language Models

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 15 de 23 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=y68RJVfGoto)

## Resumen

Clase de CS224N sobre cómo agregar conocimiento factual a los modelos de lenguaje. Repasa qué hechos ya codifican modelos como BERT y T5 y los motivos para querer un conocimiento más confiable. Presenta tres familias de técnicas (entity embeddings, memoria externa y modificación de los datos de entrenamiento) y cierra con cómo evaluar ese conocimiento mediante probes y tareas downstream.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Knowledge graph triples (sujeto, relación, objeto), Entity embeddings, Entity linking, Fusion layer, ERNIE y tarea DEA, KnowBERT, KGLM y grafo de conocimiento local, kNN-LM y datastore, WKLM y entity replacement loss, Salient span masking, Probes tipo LAMA, Sensibilidad al prompt

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=y68RJVfGoto) | **Bienvenida y logística del curso** | Recordatorios sobre milestones, cambio de grading, fecha de withdrawal y entrega de los proyectos finales. |
| [00:36](https://www.youtube.com/watch?v=y68RJVfGoto&t=36s) | **Motivación desde assignment 5 y T5** | Se recuerda que el pretraining ayuda a predecir lugares de nacimiento y que T5 responde preguntas en dominio cerrado, y se presenta el plan de la clase. |
| [02:41](https://www.youtube.com/watch?v=y68RJVfGoto&t=161s) | **Repaso de modelos de lenguaje estándar y enmascarados** | Se explica la predicción del siguiente token y de tokens enmascarados, y por qué se entrenan sobre texto sin anotar. |
| [04:16](https://www.youtube.com/watch?v=y68RJVfGoto&t=256s) | **Hechos que ya codifican los modelos de lenguaje** | Se muestran predicciones de BERT-Large con aciertos y errores, y se analizan causas como falta de datos, hechos raros y sensibilidad a la redacción. |
| [06:21](https://www.youtube.com/watch?v=y68RJVfGoto&t=381s) | **Motivación y grafos de conocimiento con triples** | Se motiva el conocimiento para tareas como relation extraction, se define un grafo de conocimiento con triples y se compara Wikidata con consultar un LM en lenguaje natural. |
| [10:00](https://www.youtube.com/watch?v=y68RJVfGoto&t=600s) | **Ventajas y desafíos de usar LMs como knowledge base** | Se comparan con las knowledge bases tradicionales en flexibilidad, interpretabilidad, confianza y facilidad para modificar hechos. |
| [12:41](https://www.youtube.com/watch?v=y68RJVfGoto&t=761s) | **Pausa y panorama de las tres familias de técnicas** | Se responden preguntas y se presentan las tres clases de técnicas que se verán: entity embeddings, memoria externa y modificación de datos. |
| [13:13](https://www.youtube.com/watch?v=y68RJVfGoto&t=793s) | **Entity embeddings y entity linking** | Se define un entity embedding como un vector por entidad y se explica entity linking con el ejemplo de Washington. |
| [17:54](https://www.youtube.com/watch?v=y68RJVfGoto&t=1074s) | **Entrenamiento de entity embeddings y fusion layer** | Se mencionan TransE, Wikipedia2Vec y BLINK, y se explica el fusion layer que combina embeddings de palabras y de entidades. |
| [21:03](https://www.youtube.com/watch?v=y68RJVfGoto&t=1263s) | **ERNIE: arquitectura con text y knowledge encoder** | Se describe ERNIE con un encoder de texto sobre BERT, un knowledge encoder con atención sobre tokens y entidades, y fusion layers apilados. |
| [24:09](https://www.youtube.com/watch?v=y68RJVfGoto&t=1449s) | **ERNIE: tarea DEA y ablaciones** | Se explica el denoising entity autoencoder como tarea de pretraining y los resultados de ablación que muestran su importancia. |
| [25:40](https://www.youtube.com/watch?v=y68RJVfGoto&t=1540s) | **Limitaciones de ERNIE y preguntas sobre el fusion layer** | Se discuten la necesidad de entity linking anotado y el pretraining extra, y por qué el fusion layer funciona mejor que concatenar embeddings. |
| [28:56](https://www.youtube.com/watch?v=y68RJVfGoto&t=1736s) | **KnowBERT: entity linker integrado al modelo** | KnowBERT entrena un entity linker dentro del modelo con su propia loss, evitando anotaciones externas, y supera a ERNIE en tareas downstream. |
| [31:32](https://www.youtube.com/watch?v=y68RJVfGoto&t=1892s) | **Memoria externa: motivación y ventajas** | Se justifica usar un key-value store independiente de los parámetros para actualizar hechos sin reentrenar y ganar interpretabilidad. |
| [34:09](https://www.youtube.com/watch?v=y68RJVfGoto&t=2049s) | **KGLM: grafo local y tres casos de predicción** | KGLM usa un LSTM que decide si el próximo token es una entidad relacionada, una entidad nueva o no es entidad, apoyándose en embeddings de entidades y relaciones. |
| [42:34](https://www.youtube.com/watch?v=y68RJVfGoto&t=2554s) | **KGLM: resultados, actualización de hechos y preguntas** | Se muestran mejoras sobre GPT-2 en completado de hechos, cómo cambiar el grafo modifica las predicciones y se responden dudas sobre el grafo local. |
| [47:16](https://www.youtube.com/watch?v=y68RJVfGoto&t=2836s) | **kNN-LM: datastore de representaciones de contexto** | Se explica cómo recuperar los vecinos más cercanos del contexto y combinar su distribución con la del LM, con buena adaptación a nuevos dominios. |
| [52:29](https://www.youtube.com/watch?v=y68RJVfGoto&t=3149s) | **WKLM: entity replacement loss** | Se reemplazan entidades por otras del mismo tipo y el modelo aprende a detectar menciones falsas, combinado con la masked LM loss. |
| [56:42](https://www.youtube.com/watch?v=y68RJVfGoto&t=3402s) | **Masking a nivel entidad y salient span masking** | Se comparan ERNIE en chino, REALM y T5 con enmascarado de frases y entidades, que mejora el conocimiento codificado en el modelo. |
| [1:01:24](https://www.youtube.com/watch?v=y68RJVfGoto&t=3684s) | **Recap de técnicas y trade-offs** | Se resumen las tres familias de técnicas con sus costos y ventajas, y se abre la pausa antes de la sección de evaluación. |
| [1:02:25](https://www.youtube.com/watch?v=y68RJVfGoto&t=3745s) | **Probes sin fine-tuning: LAMA y precision at k** | Se presenta LAMA como evaluación con closed statements sobre modelos preentrenados, comparándolos con baselines supervisados y DrQA. |
| [1:06:40](https://www.youtube.com/watch?v=y68RJVfGoto&t=4000s) | **Limitaciones de LAMA: atajos y sensibilidad al prompt** | Se muestra que el modelo puede acertar por co-ocurrencias o formas superficiales, y que pequeños cambios de redacción alteran el resultado. |
| [1:08:16](https://www.youtube.com/watch?v=y68RJVfGoto&t=4096s) | **LAMA-UHN, mining de prompts y ensembles** | Se filtran ejemplos resolubles por atajos y se mejoran los resultados buscando prompts parafraseados y promediando varios prompts. |
| [1:12:24](https://www.youtube.com/watch?v=y68RJVfGoto&t=4344s) | **Evaluación downstream: relation extraction y entity typing** | Se comparan modelos con conocimiento incorporado en TACRED y Open Entity, con ganancias de F1 frente a BERT. |
| [1:15:34](https://www.youtube.com/watch?v=y68RJVfGoto&t=4534s) | **Recap de evaluación y direcciones futuras** | Se resumen probes y tareas downstream, y se mencionan retrieval-augmented LMs, edición de conocimiento y nuevos benchmarks. |

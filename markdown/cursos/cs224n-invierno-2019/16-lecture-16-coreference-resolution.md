# Lecture 16 – Coreference Resolution

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 16 de 22 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=i19m4GzBhfc)

## Resumen

La clase de Stanford CS224N (invierno 2019) presenta la resolución de correferencia: identificar qué menciones de un texto refieren a la misma entidad. Recorre la definición de la tarea, su utilidad en QA, traducción y diálogo, la distinción entre correferencia y anáfora, y la evolución de los modelos, desde el algoritmo de Hobbs y los modelos por pares hasta los sistemas neuronales end-to-end, con sus métricas de evaluación y resultados.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Correferencia (coreference), Menciones y entidades, Anáfora y cataphora, Bridging anaphora, Split antecedents, Algoritmo de Hobbs, Winograd schemas, Mention pair model, Mention ranking con softmax, Clustering aglomerativo de entidades, Span representations con attention, Métrica B-cubed, Sesgo de género en traducción automática

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=i19m4GzBhfc&t=4s) | **Anuncios: notas de homework 5 y milestone del proyecto** | El docente avisa que las notas de la tarea 5 llegarán pronto y que el milestone del proyecto final es el martes, con feedback del equipo docente. |
| [01:39](https://www.youtube.com/watch?v=i19m4GzBhfc&t=99s) | **Definición de la tarea de correferencia** | Se introducen los conceptos de entidad y mención, y se explica que la tarea es agrupar las menciones que refieren a la misma cosa del mundo real. |
| [03:50](https://www.youtube.com/watch?v=i19m4GzBhfc&t=230s) | **Ejercicio interactivo con el cuento The Star** | La clase analiza en conjunto un cuento para identificar las menciones y sus correferencias, incluyendo antecedentes divididos y entidades con partes. |
| [11:50](https://www.youtube.com/watch?v=i19m4GzBhfc&t=710s) | **Por qué importa la resolución de correferencia** | Se argumenta que tareas como question answering, resumen y extracción de hechos fallan si no se sabe a qué entidad refiere un pronombre. |
| [12:57](https://www.youtube.com/watch?v=i19m4GzBhfc&t=777s) | **Traducción automática, pronombres y sesgo de género** | Se muestra cómo los idiomas que omiten pronombres obligan a tomar decisiones de correferencia, y cómo Google Translate reproduce estereotipos de género; también se mencionan los problemas en diálogo. |
| [16:39](https://www.youtube.com/watch?v=i19m4GzBhfc&t=999s) | **Las dos etapas: detectar menciones y agrupar** | Se plantea que la correferencia consta de detección de menciones y luego de clustering de menciones, que es el núcleo de la clase. |
| [17:43](https://www.youtube.com/watch?v=i19m4GzBhfc&t=1063s) | **Detección de menciones y pipeline clásico** | Se explica qué spans cuentan como mención (pronombres, nombres propios, sintagmas nominales), cómo se usan POS tagger, NER y parsers, y por qué los casos dudosos suelen dejarse pasar. |
| [23:33](https://www.youtube.com/watch?v=i19m4GzBhfc&t=1413s) | **Lingüística: correferencia, anáfora y cataphora** | Se diferencian correferencia y anáfora, se muestran casos como bridging anaphora y cataphora con ejemplos de Oscar Wilde, y se critica que los sistemas ignoren la dirección de la referencia. |
| [32:38](https://www.youtube.com/watch?v=i19m4GzBhfc&t=1958s) | **Algoritmo de Hobbs como baseline basado en reglas** | Se presenta el algoritmo de Hobbs (1976) sobre el árbol sintáctico como baseline clásico de resolución pronominal y sus reglas de preferencia por sujetos y proximidad. |
| [40:06](https://www.youtube.com/watch?v=i19m4GzBhfc&t=2406s) | **Winograd schemas y el límite del conocimiento sintáctico** | Se muestran ejemplos donde la estructura sintáctica es idéntica pero la respuesta depende del conocimiento del mundo, y se discute su papel como alternativa al Turing test. |
| [46:32](https://www.youtube.com/watch?v=i19m4GzBhfc&t=2792s) | **Modelos mention pair como clasificación binaria** | Se entrena un clasificador binario sobre pares de menciones, se agrupan los enlaces positivos con cierre transitivo y se advierte del riesgo de sobreclustering. |
| [51:48](https://www.youtube.com/watch?v=i19m4GzBhfc&t=3108s) | **Mention ranking con softmax y dummy NA** | Cada mención elige un único antecedente entre las previas o un token NA para indicar que es nueva, con una función de pérdida basada en la suma de probabilidades correctas. |
| [57:02](https://www.youtube.com/watch?v=i19m4GzBhfc&t=3422s) | **Features clásicas y modelos neuronales para correferencia** | Se revisan features de concordancia, similitud semántica, restricciones sintácticas y recencia, y cómo los sistemas neuronales combinan embeddings con esas mismas features. |
| [1:00:14](https://www.youtube.com/watch?v=i19m4GzBhfc&t=3614s) | **Sistema end-to-end de Lee et al. (2017)** | Se describe el modelo que va de palabras a clusters con CNN de caracteres, BiLSTM, representaciones de spans con attention para estimar el headword y pruning por scoring de menciones. |
| [1:08:44](https://www.youtube.com/watch?v=i19m4GzBhfc&t=4124s) | **Clustering de entidades y modelos bottom-up** | Se propone tratar las entidades como clusters que se van fusionando de forma aglomerativa, de modo que las decisiones fáciles ayuden a las difíciles, como en el trabajo de Clark y Manning. |
| [1:14:07](https://www.youtube.com/watch?v=i19m4GzBhfc&t=4447s) | **Métricas de evaluación y B-cubed** | Se presenta la familia de métricas (MUC, CEAF, LEA, B-cubed, BLANC) y se calcula B-cubed con precisión y recall, notando el trade-off entre sub y sobreclustering. |
| [1:16:48](https://www.youtube.com/watch?v=i19m4GzBhfc&t=4608s) | **Resultados históricos en OntoNotes** | Se comparan los resultados de sistemas basados en reglas, de machine learning clásico y neuronales sobre OntoNotes, mostrando que la tarea sigue lejos de estar resuelta. |
| [1:18:55](https://www.youtube.com/watch?v=i19m4GzBhfc&t=4735s) | **Cierre y anuncio de la charla invitada** | El docente cierra la clase, recuerda que el martes siguiente hay un speaker invitado y que se tomará asistencia para la charla. |

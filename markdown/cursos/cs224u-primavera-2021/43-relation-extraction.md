# Relation Extraction

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 43 de 63 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=4AjieiJ1CXo)

## Resumen

La clase presenta relation extraction, la tarea de extraer triples relacionales (por ejemplo, founders, worked_at o has_spouse) desde texto para acelerar la construcción de bases de conocimiento. Repasa tres paradigmas históricos: patrones escritos a mano, aprendizaje supervisado y distant supervision, y cierra con las limitaciones de esta última.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** relation extraction, triples relacionales, base de conocimiento (KB), patrones escritos a mano, aprendizaje supervisado, distant supervision, etiquetas ruidosas, diversidad del lenguaje, bag of words, ontologías, machine reading, question answering

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4AjieiJ1CXo) | **Presentación y plan de las dos clases** | Se anuncia que el tema de hoy y del miércoles es relation extraction y se describe el recorrido de las dos clases. |
| [01:08](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=68s) | **Tres paradigmas en la evolución de la tarea** | Se presentan las tres etapas: patrones a mano (años 80-90), aprendizaje supervisado (2000) y distant supervision (desde 2010). |
| [01:40](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=100s) | **Definición de la tarea: extraer triples relacionales** | Se explica cómo pasar de un documento a triples como founders(PayPal, Elon Musk) o has_spouse(Elon Musk, Talulah Riley). |
| [02:45](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=165s) | **Motivación: acelerar la construcción de bases de conocimiento** | Armar una KB a mano es lento y caro, mientras que gran parte del conocimiento ya está expresado en texto abundante en la web. |
| [03:16](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=196s) | **Visión de machine reading según Tom Mitchell** | Se cita la apuesta de Mitchell de 2005 sobre leer automáticamente el 80% del contenido factual de la web para 2015. |
| [04:17](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=257s) | **Aplicaciones: asistentes y adquisiciones de empresas** | Asistentes como Siri o Google responden preguntas fácticas con KBs enormes, y Apple compró Lattice en 2017 por su valor estratégico. |
| [05:20](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=320s) | **Aplicación: mantener ontologías de categorías** | Se muestra cómo la extracción de relaciones categoría-subcategoría ayuda a mantener taxonomías de videojuegos y otros dominios. |
| [06:23](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=383s) | **Aplicación en bioinformática: redes de regulación génica** | Se propone extraer relaciones de regulación génica de artículos científicos para luego aplicar técnicas de minería de datos. |
| [06:55](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=415s) | **Primer enfoque: patrones escritos a mano** | Se definen patrones como X is the founder of Y para encontrar instancias de la relación founders en un corpus. |
| [07:31](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=451s) | **Límites de los patrones por la diversidad del lenguaje** | Una misma relación puede expresarse de muchas formas impredecibles, por lo que los patrones fijos no escalan. |
| [08:35](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=515s) | **Aprendizaje supervisado y su costo de etiquetado** | Se explica entrenar un modelo con ejemplos positivos y negativos, con bag of words, pero etiquetar a mano resulta caro y limita el tamaño de los datos. |
| [10:09](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=609s) | **Distant supervision: derivar etiquetas desde una KB** | Se generan ejemplos de entrenamiento automáticamente: las oraciones con pares relacionados en la KB son positivas y las de pares no relacionados son negativas. |
| [11:13](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=673s) | **Supuestos y ruido en distant supervision** | Se advierte que no toda oración con dos entidades relacionadas expresa realmente la relación, lo que introduce ruido en las etiquetas. |
| [12:16](https://www.youtube.com/watch?v=4AjieiJ1CXo&t=736s) | **Limitación: requiere una KB existente de partida** | Distant supervision sirve para extender una KB existente, pero no para crear relaciones nuevas desde cero. |

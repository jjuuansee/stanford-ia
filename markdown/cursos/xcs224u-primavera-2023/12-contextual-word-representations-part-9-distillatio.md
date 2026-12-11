# Contextual Word Representations, Part 9: Distillation

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 12 de 50 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=f9cfLq9T6MI)

## Resumen

El video introduce la distillation como técnica para obtener modelos más chicos y eficientes en inferencia que mantengan buen rendimiento. Explica un espectro de objetivos de distillation, desde imitar las salidas del teacher hasta alinear estados internos y comportamiento contrafactual, y cierra con evidencia en GLUE de que BERT puede destilarse a modelos mucho más pequeños.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Distillation (knowledge distillation), Teacher y student, Eficiencia en inferencia, Soft labels y vectores de scores, Cosine loss sobre estados ocultos, Distillation de embeddings, Intervenciones contrafactuales, Co-distillation (online), Self-distillation, Multi-teacher distillation, DistilBERT, Benchmark GLUE

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=f9cfLq9T6MI) | **Introducción: eficiencia y modelos cada vez más grandes** | Se presenta la motivación de la clase: modelos cada vez más grandes como PaLM y la esperanza de que los modelos se achiquen sin perder performance. |
| [01:07](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=67s) | **La idea de teacher y student** | Se define la distillation como entrenar un student pequeño que imite el comportamiento input/output de un teacher grande y costoso. |
| [01:39](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=99s) | **Objetivos de distillation de liviano a pesado** | Se presenta la lista de objetivos ordenada de menor a mayor costo, y se aclara que suelen combinarse como promedios ponderados. |
| [02:10](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=130s) | **Entrenar al student con las salidas del teacher** | El objetivo más liviano usa solo las etiquetas que produce el teacher sobre los datos, y actúa como regularizador que ayuda a generalizar. |
| [03:11](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=191s) | **Distillation con vectores de scores completos** | Se describe el enfoque de Hinton et al. 2015, que imita el vector completo de scores del teacher, un objetivo puramente conductual. |
| [03:44](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=224s) | **Cosine loss sobre estados ocultos en DistilBERT** | DistilBERT agrega una pérdida coseno para alinear los estados de salida del teacher y el student, lo que exige forward inference del teacher. |
| [04:16](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=256s) | **Alinear estados internos y embeddings del teacher** | Se propone extender la alineación a otros estados ocultos y sobre todo a las capas de embeddings, con la intuición de que representaciones parecidas dan un student más potente. |
| [04:48](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=288s) | **Distillation con intervenciones contrafactuales** | Se explica el objetivo más pesado, de trabajo propio del autor: modificar el estado interno del teacher y forzar al student a replicar el mismo comportamiento, buscando una estructura causal similar. |
| [05:19](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=319s) | **Teacher congelado frente a variantes de entrenamiento** | Se distingue la distillation estándar con teacher congelado de las variantes multi-teacher, co-distillation (entrenamiento conjunto) y self-distillation. |
| [06:21](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=381s) | **Eficiencia y rendimiento como objetivo central** | Se plantea que el objetivo es lograr artefactos más eficientes que sigan siendo performantes, y se anuncia el resumen para NLU con GLUE. |
| [06:52](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=412s) | **Resultados en GLUE: DistilBERT, Sun et al. y Jiao et al.** | Se repasan resultados donde BERT base se reduce a 6, 3 o 4 capas manteniendo casi todo el rendimiento en GLUE, por ejemplo 97% en DistilBERT. |
| [07:26](https://www.youtube.com/watch?v=f9cfLq9T6MI&t=446s) | **Conclusión: distillation como herramienta práctica** | Se concluye que los resultados convergen en que BERT puede achicarse mucho sin perder mucho desempeño, y que la distillation es útil para llevar teachers grandes a aplicaciones prácticas. |

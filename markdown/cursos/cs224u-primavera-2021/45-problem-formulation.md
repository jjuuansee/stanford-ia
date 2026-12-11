# Problem Formulation

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 45 de 63 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=JLHL5jAHODs)

## Resumen

El video define con precisión el problema de predicción para extracción de relaciones con distance supervision: la entrada es un par de entidades (no una oración) y la salida es un booleano que indica si el par pertenece a una relación. Se explica cómo unir el corpus con la KB, cómo generar ejemplos negativos y por qué conviene tratar el problema como multi-label classification mediante binary relevance. Se cierra reformulándolo como clasificación binaria de triples KB.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** distance supervision, extracción de relaciones, corpus y KB, pares de entidades, bag of words, multi-class vs. multi-label classification, binary relevance, ejemplos negativos, falsos negativos, clasificación binaria de triples KB

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JLHL5jAHODs) | **Formulación del problema de predicción** | Se definen las entradas y salidas del problema y cómo estas decisiones afectan la unión entre corpus y KB, los negativos y la clasificación multi-etiqueta. |
| [01:42](https://www.youtube.com/watch?v=JLHL5jAHODs&t=102s) | **Unir corpus y KB: ejemplos vs. pares de entidades** | Se comparan dos formas de usar la KB: etiquetar oraciones específicas, o usar el corpus para construir una representación bag of words de cada par de entidades. |
| [05:57](https://www.youtube.com/watch?v=JLHL5jAHODs&t=357s) | **Dataset que combina corpus y KB** | Se presenta la clase de dataset que une ambas fuentes y el conteo de ejemplos por relación y de ejemplos promedio por triple. |
| [07:31](https://www.youtube.com/watch?v=JLHL5jAHODs&t=451s) | **Generación de ejemplos negativos y falsos negativos** | Se buscan pares de entidades que co-ocurren en el corpus sin relación en la KB, lo que produce muchos más negativos que positivos y puede incluir falsos negativos por la incompletitud de la KB. |
| [10:10](https://www.youtube.com/watch?v=JLHL5jAHODs&t=610s) | **Pares con múltiples relaciones y multi-label classification** | Se muestra que muchos pares pertenecen a varias relaciones, lo que justifica un enfoque multi-etiqueta, y se explica binary relevance con sus ventajas y limitaciones. |
| [13:23](https://www.youtube.com/watch?v=JLHL5jAHODs&t=803s) | **Formulación final como clasificación binaria de triples** | Se resume el problema como predecir si un triple candidato (relación, entidad1, entidad2) es válido, y se propone usar el modelo para descubrir relaciones nuevas que podrían agregarse a la KB. |

# Natural Language Inference

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 33 de 63 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=6-NV9lzm8qw)

## Resumen

Christopher Potts presenta la primera clase de la serie sobre natural language inference (NLI) del curso CS224U. Explica cómo se formula la tarea como clasificación de pares premisa-hipótesis en tres etiquetas (entails, contradicts, neutral), con ejemplos que muestran la dificultad del razonamiento de sentido común. También ubica NLI dentro del panorama de NLU y repasa cómo cambiaron los enfoques, desde la lógica y los features manuales hasta el deep learning.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Natural language inference (NLI), Premisa e hipótesis, Etiquetas entails, contradicts y neutral, Razonamiento de sentido común vs. lógica estricta, Pragmática en NLI, Textual entailment como tarea genérica (Dagan et al., 2006), Reducción de paráfrasis, resumen, IR y QA a entailment, Natural logic (MacCartney), Features manuales vs. deep learning, Datasets SNLI, MultiNLI y Adversarial NLI, Ejemplos adversariales y artefactos en datasets

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=4s) | **Presentación de la serie y materiales del curso** | Se presentan el módulo nli.py, los dos notebooks, la tarea y el bakeoff opcionales, y las lecturas principales y complementarias. |
| [01:36](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=96s) | **Formulación de NLI: premisa, hipótesis y etiquetas** | Se define la tarea como clasificación de pares premisa-hipótesis con tres etiquetas, con ejemplos como 'a turtle danced' y 'a turtle moved'. |
| [03:11](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=191s) | **Ejemplos complejos: negación, coreferencia y sentido común** | Se analizan casos como 'James Byron Dean' y las negaciones, y el caso de Mitsubishi, donde la contradicción depende de asumir el mismo evento. |
| [04:45](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=285s) | **Pragmática y la pregunta central de la tarea** | Se muestra que la inferencia se apoya en suposiciones pragmáticas sobre la autoridad de una fuente, y se plantea si la premisa justifica la hipótesis. |
| [05:47](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=347s) | **Características de NLI moderna y disputas conceptuales** | Se destacan la inferencia local y la variabilidad lingüística de los benchmarks, y se recomiendan tres papers sobre cómo definir la tarea. |
| [06:49](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=409s) | **Visión de Dagan et al.: NLI como tarea genérica** | Se lee la propuesta de Dagan et al. (2006) de usar textual entailment como tarea genérica de evaluación de inferencia semántica aplicada. |
| [07:50](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=470s) | **Reducción de tareas clásicas a entailment** | Se muestra cómo paráfrasis, resumen, recuperación de información y QA pueden formularse como relaciones de entailment entre textos. |
| [08:51](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=531s) | **Historia de enfoques: lógica, natural logic y grafos semánticos** | Se repasa la evolución desde sistemas de lógica y theorem proving frágiles hasta natural logic y representaciones con grafos semánticos más robustas. |
| [09:53](https://www.youtube.com/watch?v=6-NV9lzm8qw&t=593s) | **Features manuales vs. deep learning desde 2017** | Se explica que los modelos con features manuales lideraron hasta que, alrededor de 2017, el deep learning superó a esos enfoques gracias a nuevas arquitecturas y datasets grandes. |

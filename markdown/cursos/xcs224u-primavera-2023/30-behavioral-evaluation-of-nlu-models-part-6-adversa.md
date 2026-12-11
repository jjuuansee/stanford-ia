# Behavioral Evaluation of NLU Models, Part 6: Adversarial NLI

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 30 de 50 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=_ZkewUyBb-w)

## Resumen

El video presenta ANLI, un benchmark de NLI construido con un proceso adversarial: anotadores escriben hipótesis que engañan a un modelo state-of-the-art y luego se validan con humanos. Muestra que BERT rinde muy mal en ANLI aun después de entrenar con sus rondas, y conecta esta idea con SWAG, HellaSWAG y la plataforma Dynabench, que apuesta a benchmarks que evolucionan junto a los modelos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Entrenamiento adversarial, ANLI (Adversarial NLI), NLI: entailment, contradiction, neutral, Creación de datos con humanos en el bucle, Reason texts como supervisión indirecta, BERT en NLI, Rondas adversariales, SWAG y HellaSWAG, Benchmarks saturados, Moving post target, Dynabench, DynaSent

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_ZkewUyBb-w) | **Motivación: entrenar con ejemplos adversariales** | Se plantea usar casos adversariales en el train set, no solo en el test, porque los modelos que superaban el desempeño humano fallaban en fenómenos simples de sistematicidad y composicionalidad. |
| [01:09](https://www.youtube.com/watch?v=_ZkewUyBb-w&t=69s) | **Proceso de creación del dataset ANLI** | El anotador recibe una premisa y una condición de label, escribe una hipótesis, el modelo predice y, si lo engaña, el par se valida con otros anotadores; si no, se vuelve a intentar. |
| [02:11](https://www.youtube.com/watch?v=_ZkewUyBb-w&t=131s) | **Ejemplos y los reason texts de ANLI** | Se describen las características de los ejemplos (premisas largas, hipótesis desafiantes) y los reason texts, explicaciones de los anotadores sobre por qué el modelo podría fallar, poco usados pero útiles como supervisión indirecta. |
| [02:41](https://www.youtube.com/watch?v=_ZkewUyBb-w&t=161s) | **Resultados de BERT en ANLI por rondas** | BERT entrenado solo con SNLI y MultiNLI obtiene cerca de 20% en ANLI, y mejora al sumar datos de rondas anteriores, aunque el desempeño sigue muy por debajo de los otros benchmarks. |
| [03:43](https://www.youtube.com/watch?v=_ZkewUyBb-w&t=223s) | **Antecedentes: SWAG, HellaSWAG y co-evolución** | Zellers et al. proponen benchmarks que co-evolucionan con los modelos: SWAG fue resuelto por BERT y la respuesta fue HellaSWAG, que sigue siendo difícil. |
| [04:47](https://www.youtube.com/watch?v=_ZkewUyBb-w&t=287s) | **Moving post frente a benchmarks estáticos** | La idea es reemplazar benchmarks que se saturan con nuevos desafíos, en lugar de invertir esfuerzo en ganar décimas de punto sobre los mismos datos. |
| [05:18](https://www.youtube.com/watch?v=_ZkewUyBb-w&t=318s) | **Dynabench: plataforma y datasets derivados** | Dynabench es una plataforma open source para recolección de datos dinámica y adversarial, que ya produjo ANLI y otros datasets de QA, sentimiento y discurso de odio. |
| [05:51](https://www.youtube.com/watch?v=_ZkewUyBb-w&t=351s) | **Cierre y anticipo de DynaSent** | El profesor cierra la clase y adelanta que la próxima explicación será un análisis en profundidad de DynaSent, otro dataset derivado de Dynabench. |

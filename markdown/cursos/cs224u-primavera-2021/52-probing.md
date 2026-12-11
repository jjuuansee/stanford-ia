# Probing

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 52 de 63 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=ElDtkhqv5ZE)

## Resumen

El video introduce el probing, una técnica para analizar qué información está codificada en las representaciones ocultas de un modelo como BERT, usando modelos supervisados simples llamados probes. Explica el método, sus problemas (la capacidad del probe puede inventar información y los probes no prueban causalidad), la idea de tareas de control con la métrica de selectividad, y menciona los probes no supervisados como alternativa.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Probing, Probe models, Representaciones ocultas, BERTology, Representaciones congeladas (frozen), Probe lineal, Capacidad del probe, Tareas de control (control tasks), Selectividad, Hewitt y Liang 2019, Causalidad vs. codificación latente, Probes no supervisados

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ElDtkhqv5ZE) | **Introducción al probing y sus advertencias** | Se presenta el probing como análisis de representaciones internas y se advierte sobre sus dos problemas principales: la capacidad del probe y la falta de causalidad. |
| [02:08](https://www.youtube.com/watch?v=ElDtkhqv5ZE&t=128s) | **Método central: probe lineal sobre BERT congelado** | Se explica cómo usar BERT como generador de features para entrenar un modelo lineal que detecte información de una tarea en una capa oculta. |
| [04:43](https://www.youtube.com/watch?v=ElDtkhqv5ZE&t=283s) | **Diferencia entre probing y aprendizaje supervisado** | Se discute que un probe puede aprender la información por sí mismo, por lo que un probe más potente no significa que el modelo codifique más información. |
| [06:16](https://www.youtube.com/watch?v=ElDtkhqv5ZE&t=376s) | **Tareas de control y métrica de selectividad** | Se presentan las tareas de control de Hewitt y Liang 2019 y la selectividad como diferencia de rendimiento, mostrando que los probes más potentes pierden selectividad. |
| [08:20](https://www.youtube.com/watch?v=ElDtkhqv5ZE&t=500s) | **Limitación causal del probing con el ejemplo de la suma** | Con un modelo que suma tres enteros se muestra que un probe puede encontrar información perfectamente codificada que en realidad no tiene efecto sobre la salida. |
| [10:23](https://www.youtube.com/watch?v=ElDtkhqv5ZE&t=623s) | **Probes no supervisados y lectura recomendada** | Se mencionan los probes no supervisados como respuesta al problema de la capacidad y se recomienda el paper de Rogers et al. sobre BERTology. |

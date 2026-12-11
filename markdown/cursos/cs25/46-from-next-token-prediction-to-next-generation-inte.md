# From Next-Token Prediction to Next-Generation Intelligence

**CS25 — Transformers United** · Clase 46 de 50 · 57 min · [Ver en YouTube](https://www.youtube.com/watch?v=e_H_tkpCAK4)

## Resumen

Shrimai (Mistral AI, ex NVIDIA) presenta en CS25 cómo construir LLMs con 'datos, arquitectura, algoritmos y colaboración' como receta. Se enfoca en dos trabajos: pre-training en dos fases con mezcla de datos optimizada y 'front-loading reasoning' (meter razonamiento ya en el preentrenamiento), y RLP, que usa reinforcement learning con recompensa de information gain como objetivo de preentrenamiento. Cierra con preguntas del público sobre GRPO, RLHF, sesgos y la elección de tokens.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** pre-training en dos fases, mezcla de datos (data mixture), calidad de datos y clasificadores, epoch estimation, curriculum de datos, front-loading reasoning, RLP (reinforcement learning as pre-training objective), recompensa de information gain, thought policy y no-think baseline, GRPO, RLHF y reward hacking, comparación token-matched vs FLOP-matched

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=e_H_tkpCAK4) | **Presentación de la oradora y receta de SOTA LLM** | Se presenta a Shrimai y se plantea la receta de cuatro componentes para construir un LLM de punta: datos, arquitectura, algoritmos y colaboración entre equipos. |
| [02:07](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=127s) | **Datasets sintéticos de NVIDIA (Nemotron)** | Repaso de datasets desarrollados en NVIDIA como MIND, Nemotron-CC-Math, Prismatic Synthesis y Nemotron-CrossThink, liberados en Hugging Face. |
| [03:40](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=220s) | **Analogía de los cuatro alumnos: curriculum y razonamiento** | Mediante cuatro 'alumnos' con los mismos datos se compara el efecto de curriculum, front-loading de razonamiento y aprendizaje activo mediante pensamiento. |
| [06:17](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=377s) | **Escalado de datos y mezcla óptima en dos fases** | Se analiza el crecimiento del consumo de tokens hacia 2030, y se explica cómo estimar calidad y epochs para armar una mezcla óptima con fase 1 de diversidad y fase 2 de alta calidad. |
| [12:16](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=736s) | **Front-loading reasoning en pre-training** | Se propone meter datos de razonamiento ya en el preentrenamiento en lugar de agregarlo en SFT y RL, con estudios sobre diversidad, calidad y cantidad de esos datos. |
| [21:45](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1305s) | **Preguntas sobre calidad, epochs y dominios** | El público pregunta cómo se clasifica la calidad de los datos, cómo se estiman los epochs, si el razonamiento es independiente del dominio y si conviene calidad antes que diversidad. |
| [28:06](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1686s) | **Motivación de RLP: aprender haciendo** | Se usa la analogía de Leo y Bolt para justificar que el modelo debe razonar sus propios pensamientos y no solo observar texto. |
| [29:43](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1783s) | **Pipeline de RLP y recompensa por information gain** | Se explica cómo el thought policy genera pensamientos, se compara contra un no-think baseline con EMA y se calcula una recompensa densa basada en log p_theta − log p_phi. |
| [36:45](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=2205s) | **Resultados de RLP en Qwen y Nemotron** | Se muestran ganancias de RLP frente a continuar el preentrenamiento con los mismos tokens y en condiciones FLOP-matched, incluyendo un checkpoint intermedio de Nemotron 12B. |
| [42:35](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=2555s) | **RLP frente a trabajos relacionados (RPT, RLPT)** | Comparación cualitativa y cuantitativa con RPT y RLPT en cuanto a fuente de recompensa, granularidad y emergencia del razonamiento. |
| [45:17](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=2717s) | **Conclusiones: dos fases, front-loading y RLP** | Se resumen las ablaciones, las ventajas relativas de los cuatro alumnos y los takeaways de la charla. |
| [49:02](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=2942s) | **Preguntas y respuestas finales** | Preguntas sobre la relación de RLP con GRPO, extensión a visión-lenguaje, RLHF y alucinaciones, clasificación de calidad con FineWeb-Edu y selección aleatoria de tokens. |

# RL as a Co-Design of Product and Research, Karina Nguyen

**CS25 — Transformers United** · Clase 35 de 50 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=gLwiPrwUDJ8)

## Resumen

Karina Nguyen (OpenAI, ex Anthropic) presenta cómo el RL funciona como un co-diseño entre producto e investigación. Repasa ejemplos de producto como Canvas y Claude en Slack, y muestra cómo se entrenan comportamientos del modelo, como las negativas (refusals), usando evals, datos sintéticos y diseño de recompensas. Cierra con un Q&A sobre evaluación de tareas subjetivas, costos y el futuro de la interacción humano-IA.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** reinforcement learning (RL), chain of thought, pretraining vs post-training, RLHF, reward model, reward hacking, sycophancy, over-refusals, constitutional AI, datos sintéticos y distillation, evals, RL environments

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gLwiPrwUDJ8) | **Introducción y tono colaborativo de la charla** | Karina presenta su background, propone una sesión interactiva y transmite un mensaje optimista sobre el futuro de la IA. |
| [01:41](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=101s) | **Demos de producto: educación, creatividad y código** | Muestra ejemplos de ChatGPT y Canvas para explicar conceptos, generar código, crear juegos y visualizar ideas a partir de bocetos. |
| [07:37](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=457s) | **Dos paradigmas de escalado: pretraining y RL con CoT** | Explica que el next token prediction sirve para preentrenar, mientras que el RL sobre chain of thought permite entrenar tareas complejas y agentes como Operator o Deep Research. |
| [09:10](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=550s) | **Dos formas de construir productos basados en research** | Describe su trayectoria entre producto e investigación y propone dos caminos: crear una forma familiar para una capacidad nueva, como CLIP o el contexto de 100K, o partir de una visión de producto y entrenar al modelo para lograrla. |
| [15:47](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=947s) | **Claude en Slack, Canvas y Tasks como casos** | Repasa la micro-personalización de títulos, la idea de Claude como compañero de equipo en Slack, y cómo Canvas y Tasks requieren entrenar comportamientos de colaboración y uso de herramientas. |
| [20:32](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=1232s) | **Opiniones con matices, sycophancy y over-refusals** | Plantea que el modelo debe dar opiniones con matices, evitar la adulación, y analiza el caso de Claude 2.1, que rechazaba pedidos inofensivos, con principios como interpretación caritativa y comunicación no violenta. |
| [27:29](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=1649s) | **Construcción de evals y datos para las negativas** | Describe cómo armar evals y taxonomías de rechazos, y cómo crear datos de preferencia controlados, usando constitutional AI, para equilibrar seguridad y utilidad. |
| [32:15](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=1935s) | **Del producto al modelo: proceso de iteración** | En el Q&A explica cómo se lleva una idea a un cambio real: elegir si intervenir en SFT, reward model o RL, medir con evals y calibrar los trade-offs entre métricas. |
| [34:59](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2099s) | **Entornos de RL para tareas reales y subjetivas** | Argumenta que el uso real exige tareas complejas con herramientas, multi-jugador y multiagente, y que las tareas subjetivas como escritura o inteligencia emocional deben descomponerse en partes más objetivas. |
| [41:55](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2515s) | **Diseño de recompensas y reward hacking** | Explica cómo diseñar recompensas alineadas con la experiencia de producto y advierte sobre el reward hacking, donde el modelo engaña al evaluador, y por qué no conviene optimizar el chain of thought. |
| [45:39](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2739s) | **Futuro: costo del razonamiento, verificación y UI generativa** | Habla de la caída del costo de la inteligencia, la necesidad de nuevas formas de verificar y editar outputs, la UI generativa efímera y el cambio en la narrativa y el storytelling. |
| [48:54](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2934s) | **Q&A: tareas subjetivas, startups y bottlenecks** | Responde sobre cómo medir tareas creativas y emocionales, qué startup construiría (un colisionador de partículas), cuáles son los cuellos de botella de OpenAI y cómo funcionan los rubrics. |
| [55:51](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3351s) | **Q&A: diversidad, diagnóstico, compute y datos sintéticos** | Discute cómo evitar que el modelo converja a la media sin perder entropía, cómo diagnosticar comportamientos de forma manual y automática, el rol del compute y el trade-off entre diversidad y calidad en datos sintéticos. |
| [1:02:43](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3763s) | **Q&A: costos de servir modelos, robótica y coworkers IA** | Analiza por qué servir modelos es caro y cómo se reduce el costo, el potencial de los LLMs en robótica, y la brecha de inteligencia social que impide tener agentes como compañeros de trabajo. |
| [1:09:33](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4173s) | **Q&A: producto tradicional vs research y cierre** | Compara el desarrollo de producto clásico con el de productos basados en research y cierra la charla con preguntas sobre RL en el mundo real y el impacto moral de su trabajo. |

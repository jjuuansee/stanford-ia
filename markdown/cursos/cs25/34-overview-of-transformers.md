# Overview of Transformers

**CS25 — Transformers United** · Clase 34 de 50 · 1 h 01 min · [Ver en YouTube](https://www.youtube.com/watch?v=JKbtWimlzAE)

## Resumen

Primera clase del curso CS25 de Stanford sobre transformers: repasa embeddings, self-attention y positional encodings, y después cubre pretraining con datos (incluyendo comparaciones con el aprendizaje humano), post-training con chain-of-thought, RLHF/DPO/GRPO y agentes. Cierra con aplicaciones en visión y neurociencia, y con límites actuales como la falta de aprendizaje continuo y la eficiencia.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** word embeddings, self-attention, query, key y value, positional encodings, multi-head attention, next token prediction, two-phase pretraining, chain-of-thought, RLHF, DPO y RLAIF, GRPO, Vision Transformer (ViT) y CLIP, catastrophic forgetting, model editing (ROME, MEMIT), continual learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JKbtWimlzAE) | **Bienvenida y presentación del equipo** | Los instructores se presentan, cuentan su background e intereses de investigación y mencionan actividades paralelas. |
| [05:18](https://www.youtube.com/watch?v=JKbtWimlzAE&t=318s) | **Logística y objetivos del curso** | Se explica el nuevo sitio web, cómo acceder por Zoom y qué se espera aprender de las charlas de speakers invitados. |
| [06:22](https://www.youtube.com/watch?v=JKbtWimlzAE&t=382s) | **Embeddings, atención y positional encodings** | Se explica cómo las palabras pasan a vectores densos, la analogía query-key-value de la atención, los positional encodings y por qué el multi-head attention da el transformer completo. |
| [10:40](https://www.youtube.com/watch?v=JKbtWimlzAE&t=640s) | **Pretraining y el rol central de los datos** | Se describe el preentrenamiento como entrenamiento desde pesos aleatorios con next token prediction, y por qué los datos son el combustible principal del modelo. |
| [12:16](https://www.youtube.com/watch?v=JKbtWimlzAE&t=736s) | **Aprendizaje humano vs. LLMs con datos pequeños** | Se presenta el proyecto TinyDialogues y el experimento con CHILDES y BabyLM, que compara la eficiencia de datos de niños con la de los LLMs y prueba el efecto del curriculum. |
| [20:43](https://www.youtube.com/watch?v=JKbtWimlzAE&t=1243s) | **Two-phase pretraining a gran escala** | Se muestra que separar el preentrenamiento en una fase de datos generales y otra de datos especializados mejora el rendimiento, y que la duración óptima de la segunda fase ronda el 40%. |
| [24:54](https://www.youtube.com/watch?v=JKbtWimlzAE&t=1494s) | **Chain-of-thought y técnicas de descomposición** | Se repasan chain-of-thought, tree-of-thought, program-of-thought, Socratic questioning y computational graphs como formas de resolver problemas por pasos. |
| [29:13](https://www.youtube.com/watch?v=JKbtWimlzAE&t=1753s) | **RLHF, DPO, RLAIF y GRPO** | Se comparan los métodos de alineación: RLHF con reward model y PPO, DPO sin reward model, RLAIF con un LLM como juez, GRPO de DeepSeek, KTO y el RLHF personalizado. |
| [33:59](https://www.youtube.com/watch?v=JKbtWimlzAE&t=2039s) | **Agentes de IA y self-improvement** | Se define qué es un agente y se explican técnicas de auto-mejora como refinement, self-reflection, ReAct y LATS con Monte Carlo Tree Search. |
| [39:14](https://www.youtube.com/watch?v=JKbtWimlzAE&t=2354s) | **Vision Transformers y CLIP** | Se explica cómo ViT trata una imagen como secuencia de patches, por qué con mucho dato supera a las CNN por tener menos sesgos inductivos, y cómo CLIP alinea imagen y texto con contrastive learning. |
| [41:51](https://www.youtube.com/watch?v=JKbtWimlzAE&t=2511s) | **Transformers para fMRI y neurociencia** | Se presenta un modelo de atención cruzada que predice regiones cerebrales enmascaradas en fMRI, analiza conexiones entre redes y logra cerca de 70% de accuracy para Parkinson. |
| [47:44](https://www.youtube.com/watch?v=JKbtWimlzAE&t=2864s) | **Aplicaciones futuras y brechas hacia AGI** | Se enumeran aplicaciones posibles en educación, salud, finanzas y gaming, y se listan capacidades que aún faltan, como memoria externa, autonomía, sentido común y razonamiento ético. |
| [50:21](https://www.youtube.com/watch?v=JKbtWimlzAE&t=3021s) | **Límites de eficiencia, interpretabilidad y escalado** | Se discuten modelos chicos que corran en dispositivos, la caja negra de los LLMs y la interpretabilidad mecanicista, los rendimientos decrecientes del escalado y el catastrophic forgetting. |
| [54:30](https://www.youtube.com/watch?v=JKbtWimlzAE&t=3270s) | **Aprendizaje continuo y model editing** | Se plantea el aprendizaje continuo como problema central y se revisan ROME, MEMIT, CEM, lifelong mixture of experts, CLOB y progressive prompts, junto con sus limitaciones. |
| [1:00:19](https://www.youtube.com/watch?v=JKbtWimlzAE&t=3619s) | **Cierre y logística final** | Se resume la clase, se anuncia que cada semana habrá un speaker nuevo y se indica cómo seguir las novedades por mailing list y Discord. |

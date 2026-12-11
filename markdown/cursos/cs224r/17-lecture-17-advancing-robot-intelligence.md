# Lecture 17: Advancing Robot Intelligence

**CS224R — Deep Reinforcement Learning** · Clase 17 de 19 · 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=Hp1WBWghrak)

## Resumen

Clase invitada sobre cómo avanzar la inteligencia de los robots con reinforcement learning on-policy entrenado en simulación y transferido al mundo real (sim-to-real). Se presentan RMA (Rapid Motor Adaptation) para locomoción ciega, la extensión con visión directa desde depth, aplicaciones en manipulación diestra y drones, y los desafíos pendientes en manipulación y humanoides.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** imitation learning vs RL, on-policy, well-specified rewards, sim-to-real, domain randomization, extrinsics, Rapid Motor Adaptation, PPO, DAgger, proprioception history, egocentric depth, bitter lesson

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Hp1WBWghrak) | **Imitation learning vs reinforcement learning** | Se contrastan los casos exitosos de imitation learning (off-policy, generalistas) con los de RL (on-policy, especialistas que aprenden de datos positivos y negativos). |
| [03:11](https://www.youtube.com/watch?v=Hp1WBWghrak&t=191s) | **Ingredientes del éxito de RL: rewards y escala** | AlphaGo, reasoning en LLMs y robótica comparten rewards bien especificados y la posibilidad de correr políticas a escala, por lo que simulación es la aproximación para robots. |
| [06:50](https://www.youtube.com/watch?v=Hp1WBWghrak&t=410s) | **Resultados reales de locomoción zero-shot** | Demos de un robot cuadrúpedo ciego caminando sobre rocas, escaleras, pasto, arena y barro con exactamente los mismos pesos. |
| [08:25](https://www.youtube.com/watch?v=Hp1WBWghrak&t=505s) | **Entrenar en simulación con extrinsics y PPO** | Se randomizan parámetros físicos, la política los recibe comprimidos como extrinsics y se entrena con PPO y una reward de 10 términos. |
| [10:59](https://www.youtube.com/watch?v=Hp1WBWghrak&t=659s) | **Adaptation module y distilación con DAgger** | Se estiman los extrinsics online a partir del historial de observaciones y acciones, entrenando un student con DAgger supervisado por el teacher. |
| [13:35](https://www.youtube.com/watch?v=Hp1WBWghrak&t=815s) | **Evaluación en el mundo real y ablaciones** | Pruebas con aceite, payloads, espuma y tablones, mostrando qué pasa al apagar la adaptación y qué capturan las variables Z. |
| [18:22](https://www.youtube.com/watch?v=Hp1WBWghrak&t=1102s) | **Comparación con baselines** | RMA se compara contra política robusta, system identification, fine-tuning en inferencia y sin adaptación, con analogía a in-context learning. |
| [21:30](https://www.youtube.com/watch?v=Hp1WBWghrak&t=1290s) | **Preguntas: mejora online y fase 2** | Se discute aprender continuamente del mundo real, usar más contexto, entrenar la fase 2 directo, balancear rewards y explicar DAgger. |
| [28:56](https://www.youtube.com/watch?v=Hp1WBWghrak&t=1736s) | **Agregar visión sin mapas explícitos** | Se argumenta contra construir mapas del terreno y se propone acoplar directamente depth egocéntrico y control, con teacher entrenado con terreno perfecto. |
| [31:00](https://www.youtube.com/watch?v=Hp1WBWghrak&t=1860s) | **Demos y política final con depth y RNN** | El robot cruza stepping stones, escaleras irregulares y terreno resbaloso, con pasos emergentes sin gait predefinido. |
| [37:21](https://www.youtube.com/watch?v=Hp1WBWghrak&t=2241s) | **Baselines de visión: ciego, mapa, depth** | La política directa desde depth supera a la ciega y a la basada en mapa ruidoso, sobre todo en terrenos difíciles. |
| [38:24](https://www.youtube.com/watch?v=Hp1WBWghrak&t=2304s) | **Manipulación diestra y drones** | El mismo enfoque con proprioceptive history permite rotar objetos en la mano y controlar drones de distinta morfología. |
| [42:05](https://www.youtube.com/watch?v=Hp1WBWghrak&t=2525s) | **Humanoides y desafíos de manipulación** | Progreso en Tesla con humanoides y manipulación desde video; la manipulación se complica por falta de simulación y rewards generales. |
| [46:18](https://www.youtube.com/watch?v=Hp1WBWghrak&t=2778s) | **Apuesta por cómputo, reward models y más allá de humanos** | Se plantea apostar a la bitter lesson, a reward models generales y a que los robots superen la capacidad humana como AlphaGo. |

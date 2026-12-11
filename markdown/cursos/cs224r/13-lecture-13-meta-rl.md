# Lecture 13: Meta RL

**CS224R — Deep Reinforcement Learning** · Clase 13 de 19 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=wSiyEpvoGkA)

## Resumen

Clase de Stanford CS224R sobre meta reinforcement learning. Se plantea el problema de adaptarse rápido a nuevas tareas con poca experiencia y se presentan los métodos black-box (sequence models con memoria entrenados entre MDPs). Se discuten sus desafíos de optimización y exploración, y alternativas como posterior sampling.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** meta-RL, few-shot adaptation, in-context learning, black-box meta-RL, sequence model con memoria, exploración vs explotación, POMDP, task inference (latente z), posterior sampling (Thompson), test-time compute, goal-conditioned RL, replay buffer off-policy

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wSiyEpvoGkA) | **Repaso: multi-task y goal-conditioned RL** | Se recapitula el MDP agregado con task descriptor y el goal-conditioned RL como caso especial self-supervised. |
| [02:42](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=162s) | **Motivación: aprender como lo hacen los humanos** | Con el ejemplo de la máquina de espresso se muestra la brecha de eficiencia entre humanos y RL desde cero, y la idea de aprovechar experiencia previa. |
| [05:52](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=352s) | **Fine-tuning, multi-task y meta-learning como transfer** | Se comparan las formas de transferir conocimiento: fine-tuning, zero-shot por multi-task y few-shot por meta-learning, con la dataset como task descriptor. |
| [09:02](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=542s) | **Few-shot learning fuera de RL** | Ejemplos de clasificación de imágenes few-shot y de in-context learning en LLMs, donde el modelo condiciona en un dataset de entrenamiento. |
| [12:08](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=728s) | **Problema de meta-RL y ejemplos** | Se plantea el caso del maze y el desafío de exploración, la distribución de tareas, y aplicaciones en robots, manipulación y LLMs. |
| [16:24](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=984s) | **Meta-RL vs transfer learning: formalización** | Se aclara que meta-RL optimiza explícitamente la transferibilidad y se formaliza con notación el dataset de adaptación y las políticas de exploración y tarea. |
| [20:35](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=1235s) | **Black-box meta-RL: arquitectura y algoritmo** | Una política con memoria recibe estados, acciones y rewards a lo largo de varios episodios y se entrena sobre muchos MDPs maximizando el retorno. |
| [31:23](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=1883s) | **Arquitecturas y ejemplo de navegación en mazes** | Se ven RNNs, self-attention y deep sets, y un ejemplo de maze donde el agente explora en el primer episodio y va directo a la meta en el segundo. |
| [38:50](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=2330s) | **Meta-RL y test-time compute en LLMs** | Se conecta meta-RL con razonar en modelos como DeepSeek-R1, optimizando el uso eficiente de tokens según la dificultad del problema. |
| [42:01](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=2521s) | **Meta-RL como inferencia de tarea y POMDP** | La experiencia sirve para inferir un latente z de la tarea, por lo que meta-RL se ve como una generalización del goal-conditioned y como un POMDP. |
| [49:22](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=2962s) | **Eficiencia de muestras: on-policy vs off-policy** | Se muestra que usar un algoritmo off-policy con replay buffer por tarea hace el meta-training mucho más eficiente en datos, y se resumen ventajas y dificultades. |
| [54:05](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=3245s) | **Desafío de exploración en el entrenamiento end-to-end** | Con el ejemplo de los pasillos y el cartel, se explica el problema de chicken-and-egg entre aprender a explorar y a explotar con reward esparso. |
| [1:02:29](https://www.youtube.com/watch?v=wSiyEpvoGkA&t=3749s) | **Posterior sampling y sus limitaciones** | Se muestra la solución con Thompson sampling sobre z, su fallo cuando hay pistas informativas y otras alternativas como intrinsic rewards. |

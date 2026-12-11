# Offline RL 1 · Lecture 8

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 8 de 16 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=IEbuJtjqtMU)

## Resumen

Segunda parte de la clase sobre imitation learning: se repasa behavior cloning y DAgger, y después se deriva Max Entropy Inverse RL, que recupera una función de recompensa a partir de trayectorias de expertos. Hacia el final se pasa al feedback humano con comparaciones pareadas (Bradley-Terry) y se conecta todo con RLHF, el pipeline de ChatGPT y la tarea 3 del curso.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** Imitation learning, Behavior cloning, DAgger, Max Entropy IRL, Principio de máxima entropía, Feature matching, Frecuencias de visitación de estados, Modelo de dinámica conocido, Bradley-Terry, Reward model desde preferencias, RLHF, Condorcet, Copeland y Borda

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IEbuJtjqtMU) | **Repaso de quiz sobre behavior cloning y DAgger** | Se arranca con logística y un quiz de verdadero o falso sobre cuándo DAgger y behavior cloning necesitan experto o modelo de dinámica. |
| [03:15](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=195s) | **Motivación: de imitation learning a RLHF** | Se presenta la clase como puente entre imitation learning y RLHF, con el ejemplo de ChatGPT y el paper de DPO que va a presentar un invitado. |
| [05:22](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=322s) | **Recap: demostraciones y features de recompensa** | Se recuerda que los datos de expertos son secuencias de estados y acciones, y que con recompensa lineal en features alcanzar los mismos features equivale a obtener la misma recompensa. |
| [11:38](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=698s) | **Ambigüedad de recompensas y máxima entropía** | Se explica que varias recompensas son compatibles con los mismos datos, incluida la cero, y que el principio de máxima entropía elige una distribución sobre trayectorias como criterio de desempate, con la motivación de los taxistas de Pittsburgh. |
| [19:23](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=1163s) | **Forma exponencial de la distribución máxima entropía** | Con multiplicadores de Lagrange se deriva que la distribución de máxima entropía sobre trayectorias es proporcional a la exponencial de la recompensa, la forma de familia exponencial de Jaynes. |
| [27:23](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=1643s) | **Máxima verosimilitud para aprender la recompensa** | Se plantea maximizar la verosimilitud de los datos del experto bajo esa forma exponencial y se obtiene el gradiente como diferencia entre features observados y esperados. |
| [37:24](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=2244s) | **Gradiente sobre estados y frecuencias de visitación** | Se pasa del gradiente por trayectorias al gradiente por estados, se calculan las frecuencias de visitación con programación dinámica y se resume el algoritmo iterativo de IRL. |
| [44:54](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=2694s) | **Quiz sobre el modelo de dinámica y sus límites** | Se pregunta qué pasos necesitan el modelo de dinámica, se aclara que solo lo usan la política óptima y las frecuencias, y se señala que es un supuesto fuerte. |
| [50:53](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=3053s) | **Cierre de imitation learning y ejemplos de feedback humano** | Se resumen los alcances de Max Ent IRL, los trabajos de Chelsea Finn con recompensas generales sin modelo de dinámica, y el ejemplo de Sophie's Kitchen y TAMER como feedback humano activo. |
| [57:43](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=3463s) | **Comparaciones pareadas y modelo Bradley-Terry** | Se explica por qué comparar dos trayectorias o resultados es más fácil para una persona que dar un puntaje, y se define el modelo Bradley-Terry con su propiedad de transitividad. |
| [1:05:30](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=3930s) | **Ganadores de elección social: Condorcet, Copeland y Borda** | Se definen tres criterios de ganador a partir de comparaciones pareadas y se conectan con qué estamos optimizando al alinear LLMs con preferencias humanas. |
| [1:07:36](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=4056s) | **Reward model desde preferencias: el caso del backflip** | Se describe cómo entrenar un reward model por cross-entropy sobre pares de trayectorias y se muestra el paper de 2017 de deep RL from human preferences, que aprendió un backflip con unas 900 comparaciones. |
| [1:11:13](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=4273s) | **Logística de la tarea 3: RLHF y DPO** | Se anuncia que la tarea 3 incluye RLHF y DPO con un dataset de preferencias provisto, y que la clase siguiente tendrá la charla invitada. |
| [1:12:16](https://www.youtube.com/watch?v=IEbuJtjqtMU&t=4336s) | **Pipeline de RLHF en ChatGPT y meta-RL multitarea** | Se repasa el pipeline de SFT, reward model y PPO que usa ChatGPT, y se explica que el reward model cubre muchas tareas distintas, lo que lo vuelve un problema multitarea. |

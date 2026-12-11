# Lecture 13 - Fast Reinforcement Learning III

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 13 de 15 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=Hg_uyWezMM0)

## Resumen

La clase cierra el bloque de fast reinforcement learning: explica qué significa que un algoritmo sea PAC en MDPs, por qué MBIE-EB lo cumple (optimismo, precisión y complejidad acotada) y cómo Thompson sampling y los bonos de exploración se extienden a MDPs y a deep RL. Antes, el profesor da detalles logísticos sobre el midterm y el quiz del curso.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** PAC-MDP, Regret, MBIE-EB, Bonus de exploración, Optimismo bajo incertidumbre, Simulation lemma, Known state-action pairs, Pigeonhole principle, Thompson sampling para MDPs, Dirichlet prior, Bootstrap DQN, Exploración con deep RL

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=4s) | **Distribución de notas del midterm y regrade** | Se comparan las notas del midterm 2018 y 2019, se explica que no hay curva oficial y se informa sobre plazos de reclamos. |
| [02:44](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=164s) | **Formato del quiz individual y grupal** | Se describe el quiz de dos partes (individual y grupal con scratch-off), su peso en la nota y el problema de teoría de juegos que se discutió. |
| [08:31](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=511s) | **Fast learning: datos y marcos de evaluación** | Se retoma el objetivo de aprender rápido cuando los datos importan, con bandits y MDPs, y se mencionan las métricas de complejidad de muestra. |
| [10:06](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=606s) | **Definición de PAC y comparación con regret** | Se define formalmente un algoritmo PAC-RL con epsilon y delta, se contrasta con regret y se discuten los casos episódicos. |
| [18:47](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=1127s) | **MBIE-EB: bonus de exploración y MDP optimista** | Se explica cómo MBIE-EB construye modelos empíricos, suma un bonus a la recompensa y resuelve un MDP optimista. |
| [22:32](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=1352s) | **Condiciones suficientes para ser PAC** | Se presentan las tres condiciones de la plantilla de prueba: optimismo, precisión y complejidad de aprendizaje acotada. |
| [30:08](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=1808s) | **Prueba de optimismo de MBIE-EB por inducción** | Se demuestra con Hoeffding y una inducción sobre iteraciones de value iteration que el Q estimado es optimista respecto de Q*. |
| [49:25](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=2965s) | **Precisión: known pairs y simulation lemma** | Se define qué pares state-action son conocidos, se usa el simulation lemma para propagar el error de modelo al error de control y se introducen MDPs auxiliares. |
| [57:28](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=3448s) | **Complejidad de aprendizaje acotada y pigeonhole** | Se argumenta con el principio del palomar que cada par state-action solo puede ser desconocido un número limitado de veces, lo que acota los errores. |
| [1:02:13](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=3733s) | **Bandits bayesianos y Thompson sampling** | Se repasa Thompson sampling en bandits con priors conjugados (Beta y Bernoulli) y el concepto de probability matching. |
| [1:04:23](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=3863s) | **Thompson sampling para MDPs** | Se extiende el método a modelos MDP con priors Dirichlet sobre transiciones, muestreando un MDP y resolviéndolo en cada paso. |
| [1:08:08](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=4088s) | **Límites teóricos de la generalización en RL** | Se aclara que las garantías vistas dependen de espacios finitos y que la teoría para función de aproximación con garantías en muestras finitas sigue siendo limitada. |
| [1:10:18](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=4218s) | **Exploración con espacios grandes y bonos en deep Q-learning** | Se discute reemplazar los conteos por embeddings o densidades y añadir bonos de exploración a las actualizaciones de Q-learning en el caso model-free. |
| [1:16:03](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=4563s) | **Resultados empíricos en Montezuma's Revenge** | Se muestran resultados de un agente DQN con bonus de exploración frente a e-greedy en Montezuma's Revenge, donde el bonus avanza mucho más. |
| [1:16:36](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=4596s) | **Thompson sampling profundo: bootstrap DQN y regresión bayesiana** | Se presentan bootstrap DQN y una capa de regresión lineal bayesiana sobre embeddings como formas de incertidumbre en redes profundas. |
| [1:18:43](https://www.youtube.com/watch?v=Hg_uyWezMM0&t=4723s) | **Resumen de la sección y adelanto de meta-learning** | Se listan los conceptos a dominar (exploración vs explotación, criterios PAC y regret) y se anuncia que la próxima clase trata meta-learning. |

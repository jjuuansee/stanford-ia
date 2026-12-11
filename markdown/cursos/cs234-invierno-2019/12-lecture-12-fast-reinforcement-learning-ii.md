# Lecture 12 - Fast Reinforcement Learning II

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 12 de 15 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=jJ7JbQBTChM)

## Resumen

La clase continúa el tema de aprendizaje rápido en RL: repasa bandits, regret y optimismo ante la incertidumbre (UCB), y luego introduce Bayesian bandits con priors conjugados y Thompson sampling. Hacia el final pasa de bandits a MDPs tabulares, donde analiza inicializaciones optimistas, algoritmos model-based como MBIE-EB y las garantías PAC.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** regret, datos censurados (bandits), Upper Confidence Bound (UCB), optimismo ante la incertidumbre, inicialización optimista, prior y posterior bayesiano, conjugado Beta-Bernoulli, Thompson sampling, probability matching, regret bayesiano, PAC (Probably Approximately Correct), MBIE-EB y bonus de exploración

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jJ7JbQBTChM) | **Logística del curso y dudas sobre el proyecto** | Se responden preguntas sobre el proyecto por defecto y las entregas del milestone. |
| [00:36](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=36s) | **Repaso de la clase anterior y motivación del aprendizaje rápido** | Se ubica la clase dentro del curso y se explica por qué hace falta aprender buenas decisiones con pocos datos. |
| [01:39](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=99s) | **Marcos de evaluación: regret, éxito empírico y límites de información** | Se distinguen los marcos para evaluar algoritmos de RL, como el regret, y los estilos de enfoque como el optimismo. |
| [02:40](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=160s) | **Repaso de bandits y regret con recompensas estocásticas** | Se recuerda que en bandits solo se observa la recompensa de la acción elegida y que el regret compara con la acción óptima en esperanza. |
| [05:20](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=320s) | **Optimismo ante la incertidumbre y upper confidence bounds** | Se explica elegir el brazo con mayor cota superior de confianza y cómo esa cota baja al observar más datos del brazo. |
| [07:56](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=476s) | **Regret logarítmico de UCB frente a regret lineal de greedy** | Se demuestra que UCB logra regret logarítmico con alta probabilidad y se discute la dependencia de los gaps del problema. |
| [10:32](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=632s) | **Ejemplo del dedo roto: cálculo de UCB paso a paso** | Con tres tratamientos y recompensas Bernoulli se calculan las cotas UCB y se compara con epsilon-greedy. |
| [20:01](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=1201s) | **Cotas inferiores, sesgo de confirmación y por qué optimizar** | Se muestra que elegir por la cota inferior puede llevar a regret lineal por sesgo de confirmación. |
| [23:19](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=1399s) | **Comparación de greedy, epsilon-greedy y UCB en regret** | Se comparan los regret totales de greedy, epsilon-greedy con y sin decaimiento, y la inicialización optimista como alternativa. |
| [24:21](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=1461s) | **Bandits bayesianos: prior, posterior y regret bayesiano** | Se introduce la actualización del posterior con la regla de Bayes y la diferencia entre regret frecuentista y bayesiano. |
| [27:39](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=1659s) | **Distribuciones conjugadas y modelo Beta-Bernoulli** | Se muestra que la Beta es prior conjugado de la Bernoulli y cómo el posterior se actualiza contando éxitos y fracasos. |
| [34:28](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=2068s) | **Probability matching: idea y dificultad de cálculo** | Se plantea elegir acciones según la probabilidad de ser óptimas, un criterio intuitivo pero difícil de computar directamente. |
| [36:36](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=2196s) | **Algoritmo de Thompson sampling** | Se describe muestrear parámetros del posterior, actuar como si fueran verdaderos y luego actualizar con Bayes. |
| [41:15](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=2475s) | **Thompson sampling en el ejemplo del dedo roto** | Se simula la ejecución con priors Beta(1,1) y se muestra cómo los posteriores se concentran en el mejor brazo. |
| [51:56](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=3116s) | **Priors no binarios y elección de priors informativos** | Se discuten otras familias conjugadas como Gaussiana y Dirichlet, y el efecto de priors informativos o uniformes. |
| [54:00](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=3240s) | **Comparación de Thompson sampling y UCB en regret** | Se muestra que Thompson sampling tiene regret frecuentista bajo empíricamente y alcanza la cota de Lai y Robbins. |
| [57:13](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=3433s) | **Combinar TS y UCB, robustez al prior y PAC-Bayes** | Se debate si mezclar ambos métodos, el riesgo de optimismo excesivo y el enfoque PAC-Bayesiano. |
| [58:48](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=3528s) | **Contextual bandits y resultados retrasados** | Se presenta el caso de recomendación de noticias donde Thompson sampling supera a UCB y es más robusto ante retrasos. |
| [1:01:26](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=3686s) | **Marco PAC: errores pequeños frente a pocos errores grandes** | Se define PAC como acciones epsilon-óptimas con probabilidad 1-delta salvo un número polinomial de pasos, y se aplica al ejemplo. |
| [1:04:41](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=3881s) | **Pasaje de bandits a MDPs tabulares** | Se anticipa que los métodos de bandits se extienden a MDPs tabulares, pero con mayor complejidad por la transición de estados. |
| [1:05:47](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=3947s) | **Inicialización optimista de Q en MDPs** | Se justifica usar Rmax sobre (1 menos gamma) como cota optimista y se combina con Q-learning o SARSA. |
| [1:07:22](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=4042s) | **Q-learning optimista: garantías PAC y tasas de aprendizaje** | Se citan resultados de Even-Dar y Mansour y de Chi Jin sobre la PAC de Q-learning model-free con tasas de aprendizaje cuidadas. |
| [1:09:58](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=4198s) | **Métodos model-based: optimismo hasta tener suficientes datos** | Se describe un enfoque que asume recompensas máximas en cada par estado-acción hasta tener datos suficientes para estimar el modelo. |
| [1:12:06](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=4326s) | **MBIE-EB: estimación por intervalos con bonus de exploración** | Se presenta el algoritmo que usa conteos, modelos empíricos y un bonus que decrece con las visitas a cada par estado-acción. |
| [1:19:13](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=4753s) | **Garantías PAC de MBIE-EB y comparación con greedy** | Se muestra que MBIE-EB es PAC con cota polinomial en estados, acciones, epsilon y delta, mientras greedy puede ser exponencial. |
| [1:20:48](https://www.youtube.com/watch?v=jJ7JbQBTChM&t=4848s) | **Desempeño empírico de los algoritmos optimistas y cierre** | Se resume que los métodos optimistas funcionan mejor empíricamente en dominios toy difíciles y se anticipa la combinación con generalización. |

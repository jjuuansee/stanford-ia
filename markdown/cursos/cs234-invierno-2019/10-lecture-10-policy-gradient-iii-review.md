# Lecture 10 - Policy Gradient III & Review

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 10 de 15 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=o_i5F1zGPLs)

## Resumen

La clase termina el tema de policy gradient: explica por qué el tamaño del paso importa en RL, cómo se construye una cota de mejora monótona con la divergencia KL y cómo TRPO la vuelve práctica con una restricción de región de confianza. Después hace un repaso para el parcial, con preguntas de comprobación sobre MDPs, value/policy iteration, evaluación de políticas con DP, Monte Carlo y TD, Q-learning y convergencia con aproximación de funciones, y cierra con imitation learning y policy search.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Policy gradient, Advantage function, Baseline, Importance sampling, Mejora monótona, Divergencia KL, Total variation distance, TRPO, Value iteration y policy iteration, Bellman contraction, TD learning vs Monte Carlo, Q-learning con e-greedy, Behavior cloning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=o_i5F1zGPLs) | **Logística del parcial y plan de la clase** | Se dan las instrucciones del parcial (salas según la letra del Stanford ID y una hoja de notas) y se presenta el plan de terminar policy search y hacer un repaso. |
| [00:40](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=40s) | **Vanilla policy gradient y estimación de retornos** | Se recuerda el algoritmo de policy gradient básico, el uso de retornos y baselines, y el balance entre bias y variance al estimar el valor con bootstrapping y aproximación de funciones. |
| [05:30](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=330s) | **Tamaño del paso y mejora monótona** | Se discute cuánto avanzar sobre el gradiente, por qué en RL importa más que en supervised learning y el objetivo de garantizar mejora monótona antes de desplegar una política nueva. |
| [10:14](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=614s) | **Objetivo L, importance sampling y cotas de performance** | Se define un objetivo sustituto L que usa la distribución de estados de la política vieja, se compara con importance sampling y se muestra una cota inferior del valor usando mixture policies y distancias entre políticas. |
| [17:11](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=1031s) | **Demostración de mejora monótona con cota inferior** | Se demuestra que si la cota inferior de la política nueva supera la de la vieja, hay mejora garantizada, y se discute la dependencia de epsilon y la norma usada. |
| [24:16](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=1456s) | **TRPO: región de confianza y restricción KL** | Se presenta TRPO como versión práctica: en vez de restar la cota, se impone una restricción de divergencia KL, se aplican tres sustituciones (muestreo, importance sampling y Q) y se mencionan sus resultados. |
| [31:39](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=1899s) | **Recap de objetivos, MDPs y planning** | Se repasan los objetivos de aprendizaje del curso, las diferencias de RL con otros problemas, la propiedad de Markov, planning vs learning, y el operador de Bellman como contracción. |
| [37:58](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=2278s) | **Preguntas de comprobación: value y policy iteration** | Se discuten con votación si el valor inicial importa, si value y policy iteration dan siempre la misma solución y cuántas iteraciones necesita policy iteration en MDPs tabulares. |
| [41:40](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=2500s) | **Evaluación de políticas: DP, Monte Carlo y TD** | Se comparan dynamic programming, Monte Carlo y TD según si necesitan el modelo, si sirven para dominios continuos o no Markovianos, y si son sesgados o convergen, con preguntas de votación. |
| [50:12](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=3012s) | **Random walk y orden de actualizaciones TD** | Se resuelve un ejemplo de random walk con tres estados para calcular valores con Monte Carlo y TD, y se muestra que el orden de las actualizaciones TD cambia los valores. |
| [1:00:29](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=3629s) | **Q-learning, convergencia y exploración e-greedy** | Se explica Q-learning como bootstrapping con max, su convergencia tabular bajo condiciones de alcanzabilidad, el uso de datos de otra política y la pregunta sobre Monte Carlo en espacios grandes. |
| [1:05:57](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=3957s) | **Model-based vs model-free y convergencia MC/TD** | Se comparan la eficiencia de datos de model-based y model-free y se analiza la convergencia de Monte Carlo y TD on-policy con aproximación lineal, donde TD queda a un factor constante del mejor error cuadrático. |
| [1:09:48](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=4188s) | **Divergencia con function approximation y TD no lineal** | Se explica por qué Q-learning con aproximación de funciones puede divergir, cómo ayudan experience replay y target fijo en DQN, y se responde si TD on-policy encuentra la función de valor verdadera con features adecuadas. |
| [1:18:16](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=4696s) | **Imitation learning y policy search** | Se repasan behavior cloning y su problema de distribución de estados, el aprendizaje de recompensas por inverse RL y las razones para usar políticas estocásticas parametrizadas y reducir varianza en policy gradient. |
| [1:20:52](https://www.youtube.com/watch?v=o_i5F1zGPLs&t=4852s) | **Cierre y recomendaciones de estudio** | Se recomienda repasar las notas de clase, los check your understanding y los parciales de años anteriores, y se aclara que los temas no vistos en clase no entran en el parcial. |

# Exploration 1 · Lecture 11

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 11 de 16 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=sqYii3nd78w)

## Resumen

La clase es la primera de la segunda parte del curso sobre exploración y aprendizaje eficiente en datos. Empieza con un repaso de importance sampling y PPO, y después presenta los multi-armed bandits, el concepto de regret y por qué epsilon-greedy tiene regret lineal. Cierra con optimismo ante la incertidumbre y el algoritmo UCB1, que logra regret sublineal, con su prueba a partir de la desigualdad de Hoeffding.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** multi-armed bandits, regret, regret lineal vs sublineal, epsilon-greedy, optimismo ante la incertidumbre, UCB1, desigualdad de Hoeffding, cota de unión (union bound), cota inferior de Lai y Robbins, importance sampling, eficiencia de muestras, gap entre acciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sqYii3nd78w) | **Repaso de importance sampling y PPO** | Se revisan preguntas de la clase anterior sobre importance sampling, el supuesto de Markov y la cota de error que usa PPO. |
| [04:49](https://www.youtube.com/watch?v=sqYii3nd78w&t=289s) | **Aprender de datos y exploración estratégica** | Se explica que hasta ahora no se pensó cómo se recolectan los datos y que ahora la recolección estratégica es central en online RL. |
| [05:50](https://www.youtube.com/watch?v=sqYii3nd78w&t=350s) | **Simuladores frente a datos del mundo real** | Se compara la eficiencia computacional de los simuladores con la escasez de datos reales en salud, educación y marketing. |
| [09:02](https://www.youtube.com/watch?v=sqYii3nd78w&t=542s) | **Criterios para evaluar algoritmos de RL** | Se proponen convergencia, optimalidad y velocidad como medidas, y se ilustra la diferencia entre rendimiento promedio y garantías por caso con el ejemplo de un AI clinician. |
| [11:07](https://www.youtube.com/watch?v=sqYii3nd78w&t=667s) | **Bandits: definición y ejemplo del dedo roto** | Se define el bandit como un problema sin estados con brazos y recompensas estocásticas, y se modela el tratamiento de dedos rotos con tres brazos Bernoulli. |
| [16:49](https://www.youtube.com/watch?v=sqYii3nd78w&t=1009s) | **Estrategia greedy y por qué falla** | Se muestra que elegir siempre la acción con mayor estimación puede fijarse en una acción subóptima para siempre, por lo que hace falta explorar. |
| [19:30](https://www.youtube.com/watch?v=sqYii3nd78w&t=1170s) | **Definición de regret y gap entre acciones** | Se define el regret como la pérdida de oportunidad frente a la acción óptima, se calcula con los conteos Nt(a) y los gaps, y se la compara con maximizar la recompensa total. |
| [23:50](https://www.youtube.com/watch?v=sqYii3nd78w&t=1430s) | **Regret lineal, sublineal y epsilon-greedy** | Se muestra con ejemplos que decidir mal para siempre da regret lineal, que epsilon-greedy con epsilon fijo también es lineal y que se busca regret sublineal. |
| [33:08](https://www.youtube.com/watch?v=sqYii3nd78w&t=1988s) | **Cotas de regret y cota inferior de Lai y Robbins** | Se distinguen cotas independientes del problema y dependientes del gap, y se presenta la cota inferior logarítmica de Lai y Robbins como motivo de esperanza. |
| [36:45](https://www.youtube.com/watch?v=sqYii3nd78w&t=2205s) | **Optimismo ante la incertidumbre como principio** | Se argumenta que elegir acciones optimistas es óptimo porque una recompensa alta mejora el objetivo y una baja mejora la estimación. |
| [39:53](https://www.youtube.com/watch?v=sqYii3nd78w&t=2393s) | **Desigualdad de Hoeffding e intervalos de confianza** | Se usa la desigualdad de Hoeffding para acotar cuánto puede alejarse la media empírica de la real y construir una cota superior de confianza con probabilidad 1 - delta. |
| [44:39](https://www.youtube.com/watch?v=sqYii3nd78w&t=2679s) | **Algoritmo UCB1 y elección de delta** | Se define UCB1 como elegir el brazo con mayor cota superior, con un ejemplo numérico, y se explica que delta debe repartirse con cota de unión sobre arms y tiempos. |
| [51:41](https://www.youtube.com/watch?v=sqYii3nd78w&t=3101s) | **Prueba de regret sublineal de UCB** | Se bosqueja la prueba de que un brazo subóptimo se elige aproximadamente O(log T) veces, usando Hoeffding y la condición de que la cota superior del brazo malo supere la del óptimo. |
| [1:05:50](https://www.youtube.com/watch?v=sqYii3nd78w&t=3950s) | **Ejercicio: por qué ser pesimista falla** | Se propone un ejercicio en el que elegir por cota inferior puede producir regret lineal, porque el brazo bueno nunca se vuelve a probar. |
| [1:12:28](https://www.youtube.com/watch?v=sqYii3nd78w&t=4348s) | **Corrección de constantes y cierre de la clase** | Se corrige el álgebra de la prueba, se resume que UCB es el primer algoritmo con regret sublineal probado y se anuncia la próxima clase sobre bandits bayesianos. |

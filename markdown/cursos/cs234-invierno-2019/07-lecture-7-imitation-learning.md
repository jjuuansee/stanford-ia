# Lecture 7 - Imitation Learning

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 7 de 15 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=V7CY68zH6ps)

## Resumen

Clase 7 del curso CS234 de Stanford sobre aprendizaje por refuerzo. Repasa mejoras a DQN (Double DQN, prioritized replay, dueling y Rainbow) y explica por qué conviene usar imitation learning cuando las recompensas son escasas o los datos son caros. Cierra con behavior cloning, DAgger, inverse RL y los métodos de matching de features (MaxEnt IRL y GAIL).

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Experience replay, Fixed Q targets, Double DQN y sesgo de maximización, Prioritized experience replay, Dueling DQN, Advantage function, Rainbow, Imitation learning, Behavior cloning, Errores compuestos (covariate shift), DAgger, Inverse RL, Ambigüedad de la función de recompensa, Feature expectations (mu), Maximum Entropy IRL, GAIL

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=V7CY68zH6ps) | **Logística del curso: homework, proyectos y FAQs** | Se recuerdan las opciones de proyecto final, la importancia de leer las FAQs fijadas en Piazza antes de ir a office hours y el plan de las próximas clases. |
| [02:14](https://www.youtube.com/watch?v=V7CY68zH6ps&t=134s) | **Repaso de DQN: experience replay y fixed Q targets** | Se recuerda cómo DQN combina Q-learning con redes neuronales usando replay buffer y targets fijos para estabilizar el entrenamiento. |
| [04:24](https://www.youtube.com/watch?v=V7CY68zH6ps&t=264s) | **Double DQN y el problema del maximization bias** | Se explica cómo Double DQN separa la selección de la acción (pesos actuales) de su evaluación (pesos antiguos) y por qué alternar pesos propaga la información más rápido. |
| [11:17](https://www.youtube.com/watch?v=V7CY68zH6ps&t=677s) | **Prioritized experience replay con error TD** | Se muestra cómo priorizar transiciones según el tamaño del error DQN, con un parámetro alpha que, si vale cero, da muestreo uniforme. |
| [12:21](https://www.youtube.com/watch?v=V7CY68zH6ps&t=741s) | **Dueling DQN y la función advantage** | Se presenta la arquitectura que separa valor y advantage, por qué la descomposición no es identificable y cómo se fija con un término de normalización. |
| [16:38](https://www.youtube.com/watch?v=V7CY68zH6ps&t=998s) | **Resultados en Montezuma, consejos prácticos y Rainbow** | Se comparan los métodos en Atari, se mencionan tips de entrenamiento como usar Adam y se presenta Rainbow como combinación aditiva de mejoras. |
| [18:45](https://www.youtube.com/watch?v=V7CY68zH6ps&t=1125s) | **Resumen de DQN y motivación de la eficiencia en RL** | Se resume lo visto sobre métodos model-free con redes profundas y se plantea que la eficiencia de muestra es difícil de garantizar en MDPs grandes. |
| [20:50](https://www.youtube.com/watch?v=V7CY68zH6ps&t=1250s) | **Por qué usar imitation learning: exploración y recompensas** | Se argumenta que RL es costoso cuando los datos son caros y las recompensas son escasas, como en Montezuma's Revenge, y que la demostración de un experto puede suplirlo. |
| [24:29](https://www.youtube.com/watch?v=V7CY68zH6ps&t=1469s) | **Learning from demonstrations: setup y diferencias entre enfoques** | Se define el problema con demostraciones de un experto sin función de recompensa y se distingue behavior cloning de inverse RL y apprenticeship learning. |
| [29:51](https://www.youtube.com/watch?v=V7CY68zH6ps&t=1791s) | **Behavior cloning como aprendizaje supervisado** | Se plantea aprender la política del experto como un problema supervisado de pares estado-acción, con ejemplos históricos como ALVINN. |
| [33:01](https://www.youtube.com/watch?v=V7CY68zH6ps&t=1981s) | **Errores compuestos y cambio en la distribución de estados** | Se muestra que, en un MDP, los errores se acumulan porque las acciones propias cambian los estados que se visitan, lo que lleva a un error de orden T cuadrado. |
| [36:07](https://www.youtube.com/watch?v=V7CY68zH6ps&t=2167s) | **DAgger: agregar datos etiquetados por el experto** | Se describe DAgger, que itera ejecutando la política actual, pidiendo al experto las acciones correctas en los estados visitados y reentrenando con el dataset agregado. |
| [42:55](https://www.youtube.com/watch?v=V7CY68zH6ps&t=2575s) | **Inverse RL e identificabilidad de la recompensa** | Se muestra que sin supuestos de optimalidad no se puede inferir nada sobre la recompensa, y que aun con expertos óptimos hay muchas recompensas consistentes, como la constante cero. |
| [50:51](https://www.youtube.com/watch?v=V7CY68zH6ps&t=3051s) | **Feature expectations y matching de distribuciones de estados** | Con recompensa lineal en features se define mu como frecuencia descontada de features y se muestra que igualar mu del experto garantiza valores cercanos, con un algoritmo iterativo de apprenticeship learning. |
| [1:04:11](https://www.youtube.com/watch?v=V7CY68zH6ps&t=3851s) | **Maximum Entropy IRL y GAIL** | Se presentan MaxEnt IRL, que elige la distribución de máxima entropía compatible con los datos, y GAIL, que usa un discriminador para igualar distribuciones de estados en espacios de alta dimensión. |
| [1:09:01](https://www.youtube.com/watch?v=V7CY68zH6ps&t=4141s) | **Priors bayesianos sobre recompensas y su interpretación** | Se discute cómo inferir funciones de recompensa con un prior bayesiano que evite la solución trivial, y cuándo importa recuperar la recompensa frente a solo imitar al experto. |
| [1:11:40](https://www.youtube.com/watch?v=V7CY68zH6ps&t=4300s) | **Cierre: aplicaciones de imitation learning y desafíos abiertos** | Se resume el valor práctico de imitation learning en robótica y se plantean desafíos como no conocer la política óptima en salud o educación y combinarlo con exploración segura. |

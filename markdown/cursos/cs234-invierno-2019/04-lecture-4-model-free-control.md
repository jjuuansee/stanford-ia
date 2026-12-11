# Lecture 4 - Model Free Control

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 4 de 15 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=j080VBVGkfQ)

## Resumen

La clase de Stanford CS234 presenta el control model-free en aprendizaje por refuerzo: cómo un agente aprende buenas decisiones a partir de la experiencia directa, sin construir un modelo de dinámica ni de recompensas. Se revisa policy iteration con modelo conocido y se extiende a Monte Carlo on-policy, con políticas ε-greedy para explorar. Luego se estudian SARSA y Q-learning, sus condiciones de convergencia (GLIE) y el sesgo de maximización con double Q-learning.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Control model-free, Monte Carlo on-policy control, Política ε-greedy, Balance exploración-explotación, Mejora monotónica de la política, Optimistic initialization, GLIE (greedy in the limit of infinite exploration), SARSA, Q-learning, Off-policy learning, Sesgo de maximización, Double Q-learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=j080VBVGkfQ&t=5s) | **Logística: sesiones opcionales y crédito extra** | Se explican las sesiones opcionales de profundización, cómo anotar la asistencia con un código y el crédito extra asociado. |
| [02:43](https://www.youtube.com/watch?v=j080VBVGkfQ&t=163s) | **Motivación: decidir sin modelo del mundo** | Se plantea cómo un agente toma buenas decisiones sin conocer la dinámica ni la recompensa, con ejemplos como Backgammon y otras aplicaciones. |
| [06:53](https://www.youtube.com/watch?v=j080VBVGkfQ&t=413s) | **On-policy vs. off-policy learning** | Se distingue aprender y evaluar la política que se usa de aprender sobre políticas alternativas combinando experiencia previa. |
| [07:56](https://www.youtube.com/watch?v=j080VBVGkfQ&t=476s) | **Repaso de policy iteration con modelo conocido** | Se recuerda el algoritmo de policy iteration con dinámica y recompensa conocidas, su evaluación de política y la mejora monotónica. |
| [10:01](https://www.youtube.com/watch?v=j080VBVGkfQ&t=601s) | **Estimar Q en lugar de modelar el entorno** | Se propone estimar la función Q directamente, y se describe Monte Carlo para evaluar Q de una política on-policy. |
| [13:50](https://www.youtube.com/watch?v=j080VBVGkfQ&t=830s) | **Falta de exploración y política ε-greedy** | Se muestra que una política greedy no explora y se introduce ε-greedy como forma simple de balancear exploración y explotación, junto con optimistic initialization y el supuesto de Markov. |
| [20:17](https://www.youtube.com/watch?v=j080VBVGkfQ&t=1217s) | **Ejemplo de Monte Carlo Q con el Mars Rover** | Se trabaja un ejemplo numérico del Mars Rover con dos acciones, calculando los valores Q a partir de una trayectoria muestreada con ε-greedy. |
| [28:01](https://www.youtube.com/watch?v=j080VBVGkfQ&t=1681s) | **Demostración de mejora monotónica con ε-greedy** | Se prueba algebraicamente que extraer una nueva política ε-greedy respecto de Q de la política anterior no empeora el valor. |
| [37:31](https://www.youtube.com/watch?v=j080VBVGkfQ&t=2251s) | **Intuición y límites de Q aproximada** | Se explica intuitivamente por qué la exploración permite mejorar la política y por qué la garantía monotónica se pierde si Q solo se estima aproximadamente. |
| [44:25](https://www.youtube.com/watch?v=j080VBVGkfQ&t=2665s) | **Condición GLIE para converger al óptimo** | Se define GLIE como visitar infinitas veces todos los pares estado-acción mientras la política converge a la greedy, con ejemplo de decaimiento de ε. |
| [46:29](https://www.youtube.com/watch?v=j080VBVGkfQ&t=2789s) | **Monte Carlo Control online y ejemplo greedy** | Se combina evaluación y mejora en Monte Carlo Control online con ε decreciente, y se calcula la nueva política greedy en el ejemplo del Mars Rover. |
| [52:43](https://www.youtube.com/watch?v=j080VBVGkfQ&t=3163s) | **Métodos TD y el algoritmo SARSA** | Se extienden las actualizaciones TD al control con SARSA, que usa la siguiente acción efectivamente tomada, y se comparan sus ventajas frente a Q-learning. |
| [1:00:44](https://www.youtube.com/watch?v=j080VBVGkfQ&t=3644s) | **Condiciones de convergencia de SARSA** | Se explican las condiciones sobre los learning rates y la necesidad de GLIE, junto con los casos donde no es posible satisfacerla. |
| [1:05:32](https://www.youtube.com/watch?v=j080VBVGkfQ&t=3932s) | **Q-learning: actualización con el máximo** | Se presenta Q-learning, que actualiza usando el máximo sobre acciones siguientes, y se discute cuándo es más o menos conveniente que SARSA. |
| [1:10:51](https://www.youtube.com/watch?v=j080VBVGkfQ&t=4251s) | **Sesgo de maximización y double Q-learning** | Se muestra con un ejemplo de un solo estado que tomar el máximo de estimaciones ruidosas introduce sesgo, y se propone double Q-learning para mitigarlo. |
| [1:17:27](https://www.youtube.com/watch?v=j080VBVGkfQ&t=4647s) | **Cierre y objetivos de la clase** | Se resumen los puntos clave: entender Monte Carlo on-policy control, SARSA y Q-learning, su velocidad de propagación y las condiciones de convergencia. |

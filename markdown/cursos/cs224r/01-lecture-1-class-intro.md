# Lecture 1: Class Intro

**CS224R — Deep Reinforcement Learning** · Clase 1 de 19 · 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=EvHRQhMX7_w)

## Resumen

Primera clase del curso CS224R de Stanford, dictada por Chelsea Finn. Presenta los objetivos del curso, explica por qué estudiar deep reinforcement learning (con ejemplos en robótica, juegos, LLMs y diseño de chips) y formaliza el problema de RL: estados, observaciones, acciones, trayectorias, recompensas, políticas, value functions y MDPs.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Deep reinforcement learning, Policy (pi), Estado vs observación, Propiedad de Markov, Dinámica del entorno, Trayectoria / rollout, Función de recompensa, Expected sum of rewards, Discount factor, Value function y Q-function, MDP y POMDP, Imitation learning, policy gradients, actor-critic, model-based

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=EvHRQhMX7_w) | **Bienvenida y objetivos del curso** | Se presenta el plan de la clase, qué abarca deep RL (imitation learning, model-free/model-based, offline/online, multi-task, RL para LLMs y robots) y los objetivos de aprendizaje. |
| [01:38](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=98s) | **RL frente a aprendizaje supervisado** | En supervised learning hay pares x-y i.i.d. con respuesta directa, mientras que en RL se aprende una policy de estados a acciones con feedback indirecto y datos que dependen de la propia policy. |
| [04:15](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=255s) | **Enfoque del curso y alcance** | Se explica que el curso prioriza conceptos centrales, implementación de algoritmos y ejemplos en robótica, control y modelos de lenguaje, y se menciona CS234 como complemento más teórico. |
| [05:20](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=320s) | **Por qué estudiar deep RL** | Se dan motivos: decisiones con consecuencias, supervisión indirecta, uso en sistemas reales, aprendizaje desde la experiencia como parte de la inteligencia y problemas de investigación abiertos. |
| [08:30](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=510s) | **Aplicaciones: robots, Go, LLMs, chips** | Ejemplos de robots con patas y manipuladores, AlphaGo y la Move 37, post-training de LLMs, control de tráfico, modelos generativos y diseño de chips de TPU. |
| [11:12](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=672s) | **Aprender de la experiencia y problemas abiertos** | Chelsea cuenta su experiencia con robots que mejoran con la práctica en el mundo real y enumera desafíos abiertos como reward learning, generalización, long-horizon tasks y RL sin resets. |
| [15:25](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=925s) | **Pregunta sobre cómo se aprende la recompensa** | Se discute cómo en los ejemplos la recompensa se medía con la distancia al objetivo usando sensores específicos y por qué el reward learning es necesario en general. |
| [16:28](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=988s) | **Estados, observaciones, acciones y recompensas** | Se define cómo representar la experiencia como datos: state, observation, action, trajectory y reward function, con ejemplos de robot y chatbot. |
| [20:09](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=1209s) | **Dinámica y propiedad de Markov** | Se explica la cadena de estados y acciones, la función de dinámica P(s'\|s,a), la propiedad de Markov y el caso de observaciones parciales que requieren historia. |
| [23:48](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=1428s) | **Preguntas sobre historia y reward** | Preguntas de la clase sobre cuánta historia de observaciones se necesita, por qué la reward depende de la acción y por qué las observaciones no son independientes del pasado. |
| [26:55](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=1615s) | **Ejemplos: robot y chatbot** | Se formulan concretamente estado, acción, trayectoria y reward para un robot (a 20 Hz) y para un chatbot (mensajes del usuario, upvotes y downvotes). |
| [30:04](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=1804s) | **Ejercicio de formulación y discusión** | Se pide formular un problema de RL y se discute observación vs estado, recompensas sparse y el rol de las demostraciones para la exploración. |
| [33:43](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=2023s) | **Policies y rollouts** | Se define la policy como red neuronal con parámetros theta que muestrea acciones, el rollout o episodio, y la necesidad de memoria cuando solo hay observaciones. |
| [38:22](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=2302s) | **Objetivo de RL y distribución de trayectorias** | Se plantea maximizar la suma esperada de rewards, con las fuentes de aleatoriedad del entorno y la policy, y la probabilidad de una trayectoria. |
| [45:23](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=2723s) | **Discount factor y policies estocásticas** | Se introduce el discount factor para ponderar recompensas cercanas y se explica por qué conviene que la policy sea estocástica (exploración, modelar datos de varias personas). |
| [48:33](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=2913s) | **Value functions y familias de algoritmos** | Se presentan V y Q, y un panorama de los algoritmos del curso (imitation, policy gradients, actor-critic, value-based, model-based) y sus trade-offs. |
| [52:15](https://www.youtube.com/watch?v=EvHRQhMX7_w&t=3135s) | **Recapitulación: MDP y POMDP** | Se resume la notación vista y se nombra el marco formal de Markov decision process y partially-observable MDP. |

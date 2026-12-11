# Lecture 9 - Meta Reinforcement Learning

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 8 de 14 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=WK9mi2ZDtg4)

## Resumen

Clase de Karol Hausman sobre aprendizaje por refuerzo como introducción al tema, con foco en Markov decision processes, observabilidad parcial y tareas múltiples. Repasa policy gradients (REINFORCE) y Q-learning, incluyendo fitted Q-iteration, el caso robótico QT-Opt y técnicas de compartir datos entre tareas como hindsight relabeling.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Markov decision process (MDP), Propiedad de Markov, Observación vs. estado (observabilidad parcial), Función de recompensa, Policy gradient y log trick, REINFORCE, Imitation learning, On-policy vs. off-policy, Función Q y ecuación de Bellman, Fitted Q-iteration, Cross entropy method (CEM), Hindsight experience replay (HER)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WK9mi2ZDtg4) | **Presentación del docente y motivación de RL** | Se presenta Karol Hausman y se motiva por qué las decisiones secuenciales y sus consecuencias de largo plazo importan, usando el ejemplo del péndulo doble y el efecto mariposa. |
| [07:25](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=445s) | **Terminología: observación, estado y policy** | Se definen observación, acción, estado y policy, y se ilustra la diferencia entre estado y observación con la alegoría de la caverna de Platón. |
| [12:44](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=764s) | **Imitation learning y sus limitaciones** | Se explica aprender una policy por aprendizaje supervisado a partir de demostraciones humanas, como en el caso de conducción de NVIDIA, y se discuten sus problemas de acumulación de errores. |
| [15:17](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=917s) | **Función de recompensa y Markov decision process** | Se introduce la función de recompensa como criterio para comparar acciones y se describe el MDP con la propiedad de Markov, representada en un modelo gráfico probabilístico. |
| [19:32](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=1172s) | **Observabilidad parcial con ejemplos prácticos** | Se discute si varios problemas son totalmente observables, como el robot de alcance, el agarre desde una imagen superior y la clasificación de basura, mostrando cuándo falla la propiedad de Markov. |
| [24:54](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=1494s) | **Objetivo de RL multitarea y tareas como MDP** | Se define el objetivo de maximizar la recompensa esperada, cómo una tarea de RL se define por espacios, dinámica y recompensa, y cómo aumentar el estado con un identificador de tarea o meta permite tratar el problema multitarea como un solo MDP, con preguntas de la audiencia. |
| [33:22](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=2002s) | **Anatomía de los algoritmos RL y on-policy vs. off-policy** | Se describen las tres etapas comunes de un algoritmo de RL (generar muestras, estimar retorno, mejorar la policy) y la diferencia entre métodos on-policy y off-policy. |
| [36:33](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=2193s) | **Derivación del policy gradient y log trick** | Se deriva el gradiente del objetivo esperado usando el log trick y la factorización de la distribución de trayectorias, mostrando cómo evitar la integral intratable estimándola con muestras. |
| [47:41](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=2861s) | **REINFORCE, similitud con imitation learning y limitaciones** | Se presenta el algoritmo REINFORCE, se compara su gradiente con la máxima verosimilitud de imitation learning y se discuten sus ventajas y desventajas, como la alta varianza y la necesidad de datos on-policy. |
| [55:52](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=3352s) | **Funciones valor, Q y ecuación de Bellman** | Se repasan las funciones de valor V y Q, su relación con la policy y la ecuación de Bellman para la política óptima, base de Q-learning. |
| [1:02:41](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=3761s) | **Fitted Q-iteration y Q-learning off-policy** | Se describe el algoritmo fitted Q-iteration, que reutiliza datos de cualquier policy, fija targets con Bellman y ajusta una red neuronal Q, y se muestra cómo obtener la policy con el argmax de Q. |
| [1:05:18](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=3918s) | **QT-Opt: Q-learning a escala en robótica** | Se explica cómo maximizar Q con acciones continuas usando cross entropy method y se presenta QT-Opt, el sistema distribuido de Google para grasping robótico con resultados experimentales. |
| [1:10:34](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=4234s) | **Multi-task Q-learning y hindsight relabeling** | Se analiza cómo extender Q-learning a múltiples tareas compartiendo pesos y datos, y se introduce el hindsight relabeling (HER) con el ejemplo del hockey. |
| [1:14:56](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=4496s) | **Relabeling con ejemplos negativos y requisitos** | Se muestra cómo usar éxitos y fracasos de otras tareas, como abrir o cerrar un cajón, y por qué Q-learning off-policy aprovecha negativos mientras policy gradient no, además de los requisitos para aplicar relabeling. |
| [1:18:36](https://www.youtube.com/watch?v=WK9mi2ZDtg4&t=4716s) | **Cierre, resumen y preguntas finales** | Se resumen los temas vistos (MDP, policy gradients, Q-learning y multitarea), se listan preguntas abiertas como modelos, meta-RL y jerarquías, se recomiendan recursos como CS234, y se responden dudas sobre HER. |

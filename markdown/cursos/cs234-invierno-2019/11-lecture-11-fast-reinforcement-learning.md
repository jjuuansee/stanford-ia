# Lecture 11 - Fast Reinforcement Learning

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 11 de 15 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=RN8qpSs8ozY)

## Resumen

Esta clase de CS234 (Stanford, invierno 2019) introduce el aprendizaje por refuerzo rápido, centrado en la eficiencia muestral, que importa cuando los datos provienen de personas. Se estudia el problema de multi-armed bandits, la definición formal de regret y varios algoritmos de exploración, incluido optimismo ante la incertidumbre con UCB, y se demuestra que UCB logra regret sublineal.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Eficiencia muestral vs. eficiencia computacional, Multi-armed bandits, Regret y gap, Estrategia greedy y e-greedy, Regret lineal vs. sublineal, Optimismo ante la incertidumbre, Upper Confidence Bound (UCB), Desigualdad de Hoeffding, Cotas problem-dependent y problem-independent, Bayesian regret y Thompson sampling (próxima clase)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=4s) | **Introducción al fast RL y ubicación en el curso** | Se ubica la clase tras policy search, con la tarea de policy gradient en curso y los proyectos finales, y se presenta el tema de aprendizaje rápido por refuerzo. |
| [01:06](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=66s) | **Aplicaciones donde las personas generan los datos** | Se plantean casos como educación, salud y marketing modelados como RL, donde el agente interactúa con personas y los datos son costosos. |
| [02:13](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=133s) | **Eficiencia computacional vs. eficiencia muestral** | Se compara la costo por actualización de dynamic programming con TD learning, y se explica cuándo importa cada eficiencia: robótica y simuladores frente a pacientes o estudiantes. |
| [05:28](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=328s) | **Cuántas muestras necesita DQN para jugar Pong** | Se estima que DQN requiere de 2 a 10 millones de pasos para aprender Pong, lo que motiva la necesidad de algoritmos nuevos con mejor eficiencia muestral. |
| [06:32](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=392s) | **Criterios para evaluar la calidad de un algoritmo** | Se discuten convergencia, convergencia al óptimo y velocidad de llegada, y la necesidad de medir errores o rendimiento relativo en tiempos finitos. |
| [09:16](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=556s) | **Plan de la clase: bandits, regret, optimismo y Thompson sampling** | Se presenta la agenda de la clase y de la siguiente: bandits, definición de regret, optimismo ante la incertidumbre, Bayesian regret y probability matching. |
| [10:51](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=651s) | **Multi-armed bandits: brazos y distribuciones de recompensa** | Se define el bandit como un MDP de un solo estado con m brazos, cada uno con una distribución de recompensas desconocida, y se define Q(a) y V*. |
| [14:33](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=873s) | **Regret y gap formalizados** | Se define el regret como la pérdida de oportunidad acumulada respecto al brazo óptimo, se expresa como suma de gaps ponderados por la cantidad de pulls, y se aclara que no es observable por el agente. |
| [17:12](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=1032s) | **Greedy y e-greedy y el riesgo de quedarse con el brazo equivocado** | Se explica que greedy promedia recompensas y puede bloquearse en un brazo subóptimo por mala suerte, y que e-greedy explora con probabilidad epsilon para tener más robustez. |
| [21:27](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=1287s) | **Ejemplo del dedo roto modelado como bandit** | Se modela el tratamiento de un dedo roto con tres opciones (cirugía, buddy taping y no hacer nada), cada paciente como una pull independiente, y se discuten costos, riesgo y contexto del paciente. |
| [26:22](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=1582s) | **Simulación de greedy y e-greedy con regret acumulado** | Se calcula paso a paso el regret con recompensas Bernoulli de 0.95, 0.9 y 0.1, mostrando que greedy nunca vuelve a elegir el tercer brazo y que e-greedy sí lo hace con probabilidad fija. |
| [34:21](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=2061s) | **Regret sublineal y cotas dependientes e independientes del problema** | Se muestra que la exploración fija da regret lineal, se define regret sublineal como objetivo, y se distinguen cotas problem-dependent (en función de los gaps) y problem-independent, incluyendo la cota inferior logarítmica. |
| [39:07](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=2347s) | **Optimismo ante la incertidumbre y algoritmo UCB** | Se justifica elegir acciones con alto valor potencial, porque o se obtiene buena recompensa o se aprende algo útil, y se describe el algoritmo UCB que elige el brazo con mayor cota superior. |
| [45:00](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=2700s) | **Desigualdad de Hoeffding para construir intervalos de confianza** | Se usa la desigualdad de Hoeffding para acotar la diferencia entre la media empírica y la media real, y se despeja el término de bonus que depende de n y de t. |
| [49:47](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=2987s) | **Prueba: probabilidad de fallo de los intervalos de confianza** | Se plantea que, si todos los intervalos valen en todos los pasos, la cota superior del brazo elegido supera Q* y se acota la probabilidad de fallo con union bound sobre tiempos y brazos. |
| [1:05:11](https://www.youtube.com/watch?v=RN8qpSs8ozY&t=3911s) | **Cota de regret de UCB y resultado sublineal** | Se descompone el regret sumando y restando la cota superior, se acota con Hoeffding, se usa la desigualdad de la suma de 1/sqrt(n) y se concluye que el regret crece como sqrt(T log T), es decir, sublineal. |

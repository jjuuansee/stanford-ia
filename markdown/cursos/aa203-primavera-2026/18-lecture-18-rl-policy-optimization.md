# Lecture 18: RL Policy Optimization

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 18 de 19 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=a1g9U_5zO54)

## Resumen

Clase de Stanford AA203 sobre policy optimization en reinforcement learning. Se deriva el policy gradient y el algoritmo REINFORCE, se analiza su alta varianza y cómo reducirla con causalidad y baselines, y se presentan los métodos actor-critic (advantage actor-critic) y su uso en AlphaGo.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** policy optimization, policy gradient, REINFORCE, log-derivative trick, varianza del estimador, reward to go, baseline, métodos on-policy, actor-critic, advantage function, A2C, AlphaGo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=a1g9U_5zO54) | **Repaso y panorama de la clase** | Se ubica la clase en el roadmap: tras los métodos value-based, se pasa a policy optimization con una política parametrizada explícitamente. |
| [02:13](https://www.youtube.com/watch?v=a1g9U_5zO54&t=133s) | **Objetivo de RL y política parametrizada** | Se retoma la distribución de trayectorias del MDP y se plantea el objetivo de RL como optimización sobre los parámetros theta de la política. |
| [05:52](https://www.youtube.com/watch?v=a1g9U_5zO54&t=352s) | **Gradient ascent y estimación por sampling** | Se motiva el uso de gradient ascent sobre el objetivo y se aproxima la esperanza con rollouts y media empírica. |
| [09:43](https://www.youtube.com/watch?v=a1g9U_5zO54&t=583s) | **Derivación del policy gradient** | Con el log-derivative trick y la factorización de la trayectoria, los términos de dinámica desaparecen y queda una expresión calculable con muestras. |
| [18:17](https://www.youtube.com/watch?v=a1g9U_5zO54&t=1097s) | **Algoritmo REINFORCE** | Se presenta el ciclo de muestrear trayectorias, estimar el gradiente con retornos Monte Carlo y dar un paso en el espacio de parámetros. |
| [20:59](https://www.youtube.com/watch?v=a1g9U_5zO54&t=1259s) | **Intuición: maximum likelihood ponderado** | El policy gradient se interpreta como un gradiente de behavior cloning ponderado por el retorno, que formaliza el aprendizaje por prueba y error. |
| [26:56](https://www.youtube.com/watch?v=a1g9U_5zO54&t=1616s) | **Alta varianza del policy gradient** | Con un ejemplo de trayectorias con retornos desplazados se muestra por qué el estimador es ruidoso y cómo eso afecta la convergencia. |
| [32:53](https://www.youtube.com/watch?v=a1g9U_5zO54&t=1973s) | **Reducción de varianza: causalidad** | Se usa que una acción no afecta recompensas pasadas, por lo que se suma solo el reward to go y se reduce la varianza. |
| [35:32](https://www.youtube.com/watch?v=a1g9U_5zO54&t=2132s) | **Baselines y prueba de ausencia de sesgo** | Se introduce el baseline para centrar los retornos y se demuestra que su esperanza es cero, así que el estimador sigue siendo insesgado. |
| [43:01](https://www.youtube.com/watch?v=a1g9U_5zO54&t=2581s) | **On-policy, pros y contras** | Se discute que policy gradient es on-policy y sample-inefficient, pero maneja acciones continuas y optimiza directamente el objetivo. |
| [50:20](https://www.youtube.com/watch?v=a1g9U_5zO54&t=3020s) | **Actor-critic: critic para el reward to go** | Se reemplaza el reward to go muestreado por una función de valor parametrizada (critic) para bajar la varianza. |
| [55:51](https://www.youtube.com/watch?v=a1g9U_5zO54&t=3351s) | **Baseline de valor y advantage function** | Se muestra que el baseline V(x) es el valor esperado de Q bajo la política, lo que da la advantage function como señal de aprendizaje. |
| [1:05:24](https://www.youtube.com/watch?v=a1g9U_5zO54&t=3924s) | **Preguntas sobre el critic** | Se aclara la dependencia del critic respecto de la política y cómo se ajustan sus parámetros. |
| [1:06:27](https://www.youtube.com/watch?v=a1g9U_5zO54&t=3987s) | **Actor-critic vs fitted Q-learning y A2C** | Se compara con fitted Q-learning y se describe advantage actor-critic, que ajusta solo V usando Q ≈ r + V(siguiente), con targets Monte Carlo o TD. |
| [1:13:38](https://www.youtube.com/watch?v=a1g9U_5zO54&t=4418s) | **Caso AlphaGo y cierre** | Se revisa AlphaGo como ejemplo de policy gradient con baseline de valor, self-play y Monte Carlo tree search, y se anticipa model-based RL. |

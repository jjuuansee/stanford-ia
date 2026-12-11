# Lecture 4: Actor-Critic Methods

**CS224R — Deep Reinforcement Learning** · Clase 4 de 19 · 1 h 03 min · [Ver en YouTube](https://www.youtube.com/watch?v=oejFZShW9hU)

## Resumen

Clase de Stanford CS224R que presenta los métodos actor-critic como extensión de policy gradients. Se definen value function, Q function y advantage, y se muestra cómo estimar el valor de una policy con Monte Carlo, bootstrapping (temporal difference) y n-step returns. Finalmente se arma el algoritmo completo con dos redes, el actor y el critic.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** policy gradients, importance weights, on-policy vs off-policy, value function, Q function, advantage function, baseline, Monte Carlo estimation, bootstrapping, temporal difference, n-step returns, discount factor, actor-critic

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=oejFZShW9hU) | **Repaso de policy gradients y off-policy** | Se recapitula el policy gradient con baseline, su carácter on-policy y el uso de importance weights con sus limitaciones. |
| [03:22](https://www.youtube.com/watch?v=oejFZShW9hU&t=202s) | **Objetivos de la clase: actor-critic** | Se presenta el plan: métodos actor-critic, policy evaluation y su relación con algoritmos como PPO. |
| [04:27](https://www.youtube.com/watch?v=oejFZShW9hU&t=267s) | **Value function, Q function y advantage** | Se definen V, Q y A, y cómo se relacionan entre sí mediante esperanzas sobre las acciones de la policy. |
| [11:56](https://www.youtube.com/watch?v=oejFZShW9hU&t=716s) | **Ejemplo de la batería y preguntas** | Con el ejemplo de aprender a tocar la batería se calculan V, Q y advantage para distintas acciones. |
| [15:35](https://www.youtube.com/watch?v=oejFZShW9hU&t=935s) | **Motivación: mejorar policy gradients con Q y advantage** | Se muestra por qué reemplazar el reward-to-go ruidoso por Q o por el advantage da un gradiente mejor y aprovecha más los datos. |
| [22:57](https://www.youtube.com/watch?v=oejFZShW9hU&t=1377s) | **Estimar el advantage con solo V** | Se aproxima Q como reward más valor del próximo estado, de modo que el advantage depende solo de V. |
| [33:49](https://www.youtube.com/watch?v=oejFZShW9hU&t=2029s) | **Ajustar V con Monte Carlo** | Se entrena una red que predice el valor de un estado por regresión supervisada sobre las sumas de rewards observadas. |
| [41:35](https://www.youtube.com/watch?v=oejFZShW9hU&t=2495s) | **Bootstrapping y temporal difference** | Se usa la propia estimación del valor siguiente como target de supervisión y se discuten preguntas sobre su funcionamiento. |
| [47:53](https://www.youtube.com/watch?v=oejFZShW9hU&t=2873s) | **Ejemplo comparando Monte Carlo y bootstrap** | Con dos trayectorias se comparan las estimaciones de Monte Carlo y de bootstrapping para dos estados. |
| [52:00](https://www.youtube.com/watch?v=oejFZShW9hU&t=3120s) | **N-step returns y balance sesgo-varianza** | Se interpola entre Monte Carlo y TD de un paso usando n pasos de rewards más el valor estimado. |
| [56:14](https://www.youtube.com/watch?v=oejFZShW9hU&t=3374s) | **Discount factor gamma** | Se introduce el descuento de rewards futuros y su interpretación como probabilidad de entrar a un estado terminal. |
| [1:00:27](https://www.youtube.com/watch?v=oejFZShW9hU&t=3627s) | **Algoritmo actor-critic completo y repaso** | Se arma el ciclo con dos redes, actor y critic, y se resume la diferencia con policy gradients. |

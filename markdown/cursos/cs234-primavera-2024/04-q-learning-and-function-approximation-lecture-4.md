# Q learning and Function Approximation · Lecture 4

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 4 de 16 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=b_wvosA70f8)

## Resumen

Clase de Stanford CS234 sobre aprendizaje por refuerzo sin modelo: primero se revisan políticas estocásticas, epsilon-greedy y los métodos de control Monte Carlo, SARSA y Q-learning en el caso tabular. Después se pasa a la aproximación de funciones con redes neuronales, sus problemas de estabilidad y el DQN que aprendió a jugar Atari desde píxeles.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Q-learning, DQN, epsilon-greedy, Exploración vs. explotación, Monte Carlo control, SARSA (on-policy), Q-learning (off-policy), Condiciones GLIE, Robbins-Monro (tasas de aprendizaje), Aproximación de funciones, Deadly triad, Experience replay, Q-targets fijos, Double DQN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=b_wvosA70f8) | **Introducción a DQN y jugar Atari desde píxeles** | Se presenta el hito de DeepMind de agentes que aprenden a jugar videojuegos desde píxeles y se anuncia el temario de la clase. |
| [02:35](https://www.youtube.com/watch?v=b_wvosA70f8&t=155s) | **Repaso: políticas deterministas y falta de datos** | Se discute en la encuesta de Ed por qué una política determinista no da datos sobre otras acciones en el mismo estado. |
| [06:42](https://www.youtube.com/watch?v=b_wvosA70f8&t=402s) | **Objetivos: control model-free a partir de experiencia** | Se plantea aprender una política óptima directamente de la experiencia, sin modelo explícito de dinámica ni de recompensa, y se anuncia el paso a Q-learning profundo. |
| [08:17](https://www.youtube.com/watch?v=b_wvosA70f8&t=497s) | **Políticas estocásticas y dilema exploración-explotación** | Se explica que una política estocástica prueba varias acciones y que explorar tiene el costo de explotar menos el conocimiento actual. |
| [11:02](https://www.youtube.com/watch?v=b_wvosA70f8&t=662s) | **Epsilon-greedy y garantía de mejora monótona** | Se define la política epsilon-greedy, con la analogía del restaurante, y se muestra que la mejora de política sigue siendo monótona con este tipo de políticas. |
| [14:43](https://www.youtube.com/watch?v=b_wvosA70f8&t=883s) | **Control Monte Carlo: evaluación de la política** | Se recuerda la evaluación Monte Carlo con retornos de episodios completos y se muestra cómo usar políticas epsilon-greedy en ella. |
| [17:51](https://www.youtube.com/watch?v=b_wvosA70f8&t=1071s) | **Monte Carlo online control y preguntas sobre el bucle** | Se describe el algoritmo que alterna un episodio de evaluación con una mejora de política epsilon-greedy, y se responden dudas sobre el índice k y la política usada. |
| [22:14](https://www.youtube.com/watch?v=b_wvosA70f8&t=1334s) | **¿Q estima Q pi_k? Discusión sobre el control Monte Carlo** | Se analiza por qué Q no es una estimación fiel de Q pi_k, ya que promedia políticas que cambian y usa un solo rollout por vez. |
| [31:12](https://www.youtube.com/watch?v=b_wvosA70f8&t=1872s) | **Condiciones GLIE y convergencia a Q estrella** | Se presenta GLIE, que exige visitar infinitamente todos los pares estado-acción y volverse greedy en el límite, como condición para converger a Q*. |
| [36:30](https://www.youtube.com/watch?v=b_wvosA70f8&t=2190s) | **SARSA: control TD on-policy** | Se introduce SARSA con su regla de actualización usando la acción realmente tomada, el manejo de estados terminales y la diferencia con Monte Carlo. |
| [43:22](https://www.youtube.com/watch?v=b_wvosA70f8&t=2602s) | **Convergencia tabular de SARSA y Robbins-Monro** | Se explica que SARSA converge a Q* bajo GLIE y condiciones sobre las tasas de aprendizaje, con referencia a la aproximación estocástica. |
| [46:34](https://www.youtube.com/watch?v=b_wvosA70f8&t=2794s) | **Q-learning off-policy: el máximo sobre acciones** | Se presenta Q-learning, que usa el máximo sobre la siguiente acción en vez de la acción tomada, y así aprende Q* aun con una política de comportamiento distinta. |
| [52:23](https://www.youtube.com/watch?v=b_wvosA70f8&t=3143s) | **Aproximación de funciones y gradiente estocástico** | Se motiva la aproximación de funciones para espacios grandes, como píxeles, y se muestra cómo ajustar Q con pérdida de error cuadrático medio mediante SGD. |
| [57:52](https://www.youtube.com/watch?v=b_wvosA70f8&t=3472s) | **Monte Carlo y TD con aproximación de funciones** | Se describe cómo reemplazar la tabla por parámetros usando el retorno observado como objetivo en Monte Carlo y el bootstrapping en TD. |
| [1:01:32](https://www.youtube.com/watch?v=b_wvosA70f8&t=3692s) | **Control con aproximación: SARSA y Q-learning con redes** | Se extienden SARSA y Q-learning al caso con función aproximadora, típicamente una red neuronal profunda. |
| [1:03:05](https://www.youtube.com/watch?v=b_wvosA70f8&t=3785s) | **The deadly triad y riesgos de divergencia** | Se explica que bootstrapping, aproximación de funciones y aprendizaje off-policy juntos pueden hacer que Q no converja, y se cita el ejemplo de Gordon de 1995. |
| [1:05:47](https://www.youtube.com/watch?v=b_wvosA70f8&t=3947s) | **Motivación de DQN: correlación y targets no estacionarios** | Se identifican los problemas de datos no i.i.d. y de objetivos que cambian con los pesos como las causas de la inestabilidad. |
| [1:07:55](https://www.youtube.com/watch?v=b_wvosA70f8&t=4075s) | **Experience replay: reuso de datos y decorrelación** | Se describe el buffer de replay, que guarda transiciones pasadas y las muestrea al azar para mejorar la eficiencia de datos y romper correlaciones. |
| [1:09:31](https://www.youtube.com/watch?v=b_wvosA70f8&t=4171s) | **Q-targets fijos y pseudocódigo de DQN** | Se introducen los pesos objetivo que se actualizan periódicamente, se recorre el pseudocódigo de DQN y se discute el costo de memoria que implica. |
| [1:14:02](https://www.youtube.com/watch?v=b_wvosA70f8&t=4442s) | **Arquitectura CNN de DQN y ablations en Atari** | Se describe la red convolucional que devuelve un valor Q por acción y se muestran resultados donde el replay aporta más que la red profunda sola. |
| [1:16:41](https://www.youtube.com/watch?v=b_wvosA70f8&t=4601s) | **Double DQN, resumen y adelanto de policy gradient** | Se mencionan las mejoras posteriores como Double DQN, se resumen los objetivos de la clase y se anuncia que la próxima clase cubre policy gradient. |

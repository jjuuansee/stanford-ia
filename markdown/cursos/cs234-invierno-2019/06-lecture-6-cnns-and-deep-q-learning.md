# Lecture 6 - CNNs and Deep Q Learning

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 6 de 15 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=gOV8-bC1_KU)

## Resumen

La clase introduce el aprendizaje profundo de forma breve y se concentra en Deep Q-Learning (DQN). Explica por qué la aproximación de funciones con redes neuronales es necesaria cuando los espacios de estado son enormes, cómo funcionan las CNN para imágenes y cómo DQN usa experience replay y target networks para estabilizar el entrenamiento en Atari, junto con mejoras posteriores como Double DQN, prioritized replay y dueling networks.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Aproximación de funciones con pesos W, Aproximación lineal de la función de valor, Averagers y contracción en Bellman, Redes neuronales profundas y regla de la cadena, Funciones de activación ReLU y sigmoide, Aproximación universal de funciones, Convolución, filtros, stride y weight sharing, Tríada letal: function approximation, bootstrapping y off-policy, Deep Q-Learning (DQN), Experience replay, Fixed Q-targets (target network), Double DQN, prioritized replay y dueling DQN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gOV8-bC1_KU) | **Logística del curso: homework 2 y proyectos** | Se anuncian la tarea 2, el uso de TensorFlow, las sesiones de repaso de deep learning y la entrega de propuestas de proyecto. |
| [02:09](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=129s) | **Repaso de aproximación lineal de la función de valor** | Se ubica la clase dentro del curso y se recuerda la aproximación lineal de valor con features, la función de pérdida y el descenso por gradiente. |
| [07:30](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=450s) | **Aproximadores no paramétricos y averagers** | Se discuten métodos tipo kernel y k-vecinos, su escalado exponencial con la dimensión y sus garantías de convergencia como averagers. |
| [11:41](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=701s) | **Redes neuronales profundas y backpropagation** | Se presenta una red profunda como composición de funciones y se explica cómo la regla de la cadena permite propagar gradientes y actualizar los pesos. |
| [16:00](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=960s) | **Funciones de activación y aproximación universal** | Se comparan transformaciones lineales y no lineales como sigmoide y ReLU, y se señala que una red con una capa oculta suficientemente grande puede representar cualquier función. |
| [20:10](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=1210s) | **Motivación de las redes convolucionales para visión** | Se argumenta que las imágenes tienen mucha dimensionalidad y estructura espacial, y que las CNN reducen parámetros compartiendo pesos entre regiones. |
| [23:20](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=1400s) | **Filtros, stride, padding y pooling en CNN** | Se explica cómo un filtro recorre la imagen con stride y padding, cómo se extraen features como bordes y cómo el pooling reduce la resolución. |
| [29:35](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=1775s) | **Historia del deep RL y la tríada letal** | Se repasan TD-Backgammon, los resultados de los 90 que mostraron divergencia al combinar function approximation, bootstrapping y off-policy, y el resurgimiento con DeepMind. |
| [35:52](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=2152s) | **Q-learning con redes profundas y sus problemas** | Se plantea usar una red para estimar Q(s,a) y se identifican la correlación entre muestras y los targets no estacionarios como fuentes de inestabilidad. |
| [41:10](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=2470s) | **Experience replay y fixed Q-targets en DQN** | Se describe cómo DQN guarda transiciones en un buffer, muestrea minibatches y congela los pesos usados para el target, con explicaciones de por qué esto estabiliza el entrenamiento. |
| [56:13](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=3373s) | **Resumen de DQN y demo en Breakout** | Se resume el algoritmo completo (replay, target network, epsilon-greedy) y se muestra la evolución de un agente que aprende a jugar Breakout desde píxeles. |
| [1:00:00](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=3600s) | **Resultados en Atari y ablation de componentes** | Se comparan los resultados de DQN con humanos en unos 50 juegos y se muestra que experience replay es el componente que más mejora el desempeño. |
| [1:03:40](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=3820s) | **Double DQN y el sesgo de maximización** | Se explica que el máximo de valores estimados sesga al alza y cómo Double DQN separa la selección de la acción de la evaluación usando dos conjuntos de pesos. |
| [1:05:50](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=3950s) | **Prioritized replay y el orden de muestreo** | Con el ejemplo del Mars Rover se muestra que el orden de las actualizaciones importa, y se propone priorizar transiciones según su error TD. |
| [1:16:15](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=4575s) | **Dueling DQN y la función de ventaja** | Se presenta la arquitectura que separa la estimación del valor del estado y la ventaja de cada acción, y se comentan sus beneficios y la falta de identificabilidad. |
| [1:18:23](https://www.youtube.com/watch?v=gOV8-bC1_KU&t=4703s) | **Consejos prácticos antes de correr en Atari** | Se recomienda validar primero Q-learning con el caso lineal antes de entrenar en Atari, porque cada corrida puede tardar horas. |

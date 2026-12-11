# Lecture 9 - Deep Reinforcement Learning

**CS230 — Deep Learning (Otoño 2018)** · Clase 9 de 10 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=NP2XqpgTJyo)

## Resumen

La clase introduce el aprendizaje por refuerzo profundo (deep RL) y muestra cómo reemplazar la Q-table de Q-Learning por una red neuronal convolucional, usando un ejemplo de juguete, la ecuación de Bellman y el juego Breakout. Explica los trucos de entrenamiento del DQN (target fijo, experience replay y epsilon-greedy) y cierra con un invitado que presenta AlphaGo, policy gradients, meta-learning y exploración en Montezuma's Revenge.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Deep Q-Learning (DQN), Q-table, Ecuación de Bellman, Retorno descontado (gamma), Policy, Target fijo, Experience replay, Epsilon-greedy, Frame stacking (preprocesamiento), Policy gradients, Meta-learning, Recompensa intrínseca

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NP2XqpgTJyo) | **Introducción y motivación del deep RL** | Se presenta la clase como la unión entre deep learning y reinforcement learning, y se plantea por qué el deep learning funciona como aproximador de funciones. |
| [02:13](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=133s) | **Casos históricos: AlphaGo y DQN en Atari** | Se repasan AlphaGo, que vence a campeones de Go, y el paper de DeepMind donde un mismo DQN supera a humanos en varios juegos de Atari. |
| [04:19](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=259s) | **Por qué Go no se resuelve con aprendizaje supervisado** | Se analiza el juego de Go como problema: el espacio de estados es enorme, las etiquetas de probabilidad de victoria no existen y las jugadas de expertos no garantizan buen desempeño ni generalización. |
| [10:13](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=613s) | **RL para decisiones secuenciales con recompensas diferidas** | Se define RL como aprendizaje de secuencias de decisiones con etiquetas retrasadas, y se ilustra con robótica, juegos y subastas publicitarias en tiempo real. |
| [12:20](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=740s) | **Entorno de juguete y definición de retorno descontado** | Se describe un entorno de cinco estados con recompensas definidas por humanos y se justifica el retorno descontado con gamma = 0.9 frente a la suma simple. |
| [18:09](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=1089s) | **Q-table, árbol de decisiones y ecuación de Bellman** | Se construye la Q-table iterando hacia atrás los valores descontados de cada acción, se formula la ecuación de Bellman y se define la policy como argmax sobre la tabla. |
| [28:22](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=1702s) | **Q-network: pérdida de regresión y target de Bellman** | Se reemplaza la tabla por una red que recibe el estado y devuelve un score por acción, se entrena con pérdida L2 contra un target basado en Bellman y se discute la posible divergencia. |
| [36:27](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=2187s) | **Target fijo para estabilizar el backpropagation** | Se explica por qué el target no debe propagar gradiente, usando dos redes en paralelo, una fija y otra que se actualiza, para evitar un bucle de retroalimentación inestable. |
| [39:36](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=2376s) | **Pseudocódigo base del DQN** | Se recorre el algoritmo completo: inicialización de la red, bucle de episodios y pasos de tiempo, cálculo del target con doble forward propagation y actualización con gradient descent. |
| [41:12](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=2472s) | **Breakout: entrada en píxeles, frame stacking y CNN** | Se decide usar píxeles como entrada, se justifica apilar cuatro frames para captar la dirección de la pelota, se aplican escala de grises y recorte, y se describe la CNN tipo DeepMind. |
| [49:48](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=2988s) | **Estados terminales y experience replay** | Se ajusta el target para estados terminales, se explica por qué la exploración genera datos correlacionados y se introduce la replay memory para muestrear mini-batches decorrelacionados. |
| [58:11](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=3491s) | **Exploración vs. explotación con epsilon-greedy** | Se usa la analogía del camino al trabajo para mostrar que la política greedy puede nunca descubrir recompensas mayores, y se propone una probabilidad epsilon de acción aleatoria. |
| [1:03:38](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=3818s) | **Pseudocódigo final y conocimiento humano en Atari** | Se integran replay, estados terminales, epsilon-greedy y preprocesamiento en el pseudocódigo, y se compara el aprendizaje sin conocimiento humano con el caso de Montezuma's Revenge. |
| [1:06:48](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=4008s) | **Invitado: AlphaGo, tree search y self-play** | Ramtin Keramati presenta cómo AlphaGo combina tree search con redes de valor y de policy, entrenadas desde cero mediante self-play. |
| [1:10:32](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=4232s) | **Policy gradients, PPO y self-play competitivo** | Se contrasta optimizar la policy directamente con optimizar Q, se muestran ejemplos de PPO, OpenAI Five y agentes competitivos, y se discute el overfitting al rival. |
| [1:14:18](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=4458s) | **Meta-learning para adaptarse con pocos gradientes** | Se explica entrenar sobre una distribución de tareas similares para que el agente se adapte a una tarea nueva con muy pocos pasos de gradiente (MAML). |
| [1:15:50](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=4550s) | **Exploración con recompensa intrínseca por conteo** | Se explica por qué las recompensas escasas hacen fallar el epsilon-greedy en Montezuma's Revenge, y se propone premiar estados poco visitados con una recompensa intrínseca. |
| [1:18:05](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=4685s) | **Imitation learning y preguntas** | Se presenta imitation learning para casos donde la recompensa es difícil de definir, como manejar en autopista, y se mencionan GAIL y algunas preguntas de la audiencia. |
| [1:19:41](https://www.youtube.com/watch?v=NP2XqpgTJyo&t=4781s) | **Logística: proyecto final y próxima sesión** | Se avisa que no habrá assignment la semana siguiente, se recomienda dedicar tiempo al proyecto con mentoría de equipos y se anuncia la lectura de los papers de YOLO. |

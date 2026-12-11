# Lecture 5: Deep Reinforcement Learning

**CS230 — Deep Learning (Otoño 2025)** · Clase 5 de 9 · 1 h 45 min · [Ver en YouTube](https://www.youtube.com/watch?v=4E27qlfYw0A)

## Resumen

Clase de Stanford CS230 sobre deep reinforcement learning. Se explica el marco de RL (agente, entorno, reward, Bellman), se pasa de Q-tables a deep Q-learning con trucos como experience replay y epsilon-greedy, y se cierra con RLHF para alinear modelos de lenguaje con preferencias humanas.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Q-learning, Bellman optimality equation, Q-table, discount factor, policy, experience replay, epsilon-greedy, exploración vs explotación, PPO, SFT, reward model, RLHF

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4E27qlfYw0A) | **Agenda y motivación del deep RL** | Se presenta el plan de la clase y los hitos de RL: Atari, AlphaGo, StarCraft/DOTA y RLHF. |
| [04:58](https://www.youtube.com/watch?v=4E27qlfYw0A&t=298s) | **Por qué supervised learning falla en Go** | Se discuten los problemas de entrenar Go con datos etiquetados: estados no cubiertos, falta de estrategia y ground truth mal definido. |
| [10:41](https://www.youtube.com/watch?v=4E27qlfYw0A&t=641s) | **Qué es RL y sus aplicaciones** | RL como secuencias de buenas decisiones, que se aprende por experiencia; ejemplos en robótica, conducción y publicidad. |
| [13:49](https://www.youtube.com/watch?v=4E27qlfYw0A&t=829s) | **Vocabulario: agente, estado, acción, reward** | Se definen agente, entorno, estado vs observación, reward y transición. |
| [17:31](https://www.youtube.com/watch?v=4E27qlfYw0A&t=1051s) | **Ejemplo del reciclaje y retorno descontado** | Un entorno de cinco estados sirve para definir recompensas, estados terminales y el discount gamma. |
| [23:49](https://www.youtube.com/watch?v=4E27qlfYw0A&t=1429s) | **Q-table por backtracking** | Se construye la Q-table recorriendo el árbol hacia atrás para calcular los retornos descontados. |
| [30:45](https://www.youtube.com/watch?v=4E27qlfYw0A&t=1845s) | **Ecuación de Bellman y policy** | Se presenta la ecuación de optimalidad de Bellman y la policy como argmax de Q, y el límite de las tablas grandes. |
| [35:02](https://www.youtube.com/watch?v=4E27qlfYw0A&t=2102s) | **Deep Q-learning: entrenar la red** | Se reemplaza la tabla por una red neuronal y se usa Bellman para generar los targets y una loss L2. |
| [51:22](https://www.youtube.com/watch?v=4E27qlfYw0A&t=3082s) | **Pseudocódigo de Q-learning** | Se resume el loop de entrenamiento por episodios y pasos con dos forward passes por iteración. |
| [53:32](https://www.youtube.com/watch?v=4E27qlfYw0A&t=3212s) | **Caso Breakout y pre-processing** | Se define input y output de la red para Breakout, con grayscale, recorte, historial de frames y arquitectura convolucional. |
| [1:01:24](https://www.youtube.com/watch?v=4E27qlfYw0A&t=3684s) | **Terminal states y experience replay** | Se manejan los estados terminales y se introduce el replay memory para reducir correlación y reusar datos. |
| [1:10:13](https://www.youtube.com/watch?v=4E27qlfYw0A&t=4213s) | **Exploración vs explotación, epsilon-greedy** | Se muestra cómo el agente puede quedar atascado y se agrega aleatoriedad con epsilon; se junta el algoritmo completo. |
| [1:17:34](https://www.youtube.com/watch?v=4E27qlfYw0A&t=4654s) | **Resultados en Atari y evaluación** | Se muestran resultados en varios juegos y se discute cómo medir la calidad del agente. |
| [1:20:11](https://www.youtube.com/watch?v=4E27qlfYw0A&t=4811s) | **Montezuma, PPO y self-play** | Se tratan recompensas muy demoradas, imitation learning, PPO frente a DQN y ejemplos de self-play y AlphaGo. |
| [1:30:37](https://www.youtube.com/watch?v=4E27qlfYw0A&t=5437s) | **Pretraining y supervised fine-tuning** | Se repasa next token prediction, por qué no alcanza para ser útil y cómo SFT imita respuestas humanas. |
| [1:37:00](https://www.youtube.com/watch?v=4E27qlfYw0A&t=5820s) | **Reward model y RLHF** | Se entrena un reward model con preferencias humanas y se plantea RLHF con el modelo de lenguaje como agente y reward esparso. |

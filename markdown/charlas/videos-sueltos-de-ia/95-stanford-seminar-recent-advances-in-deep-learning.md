# Stanford Seminar - Recent Advances in Deep Learning

**Videos sueltos de IA** · Clase 95 de 98 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=UAq961jQjYg)

## Resumen

Charla de Google Research (Oriol Vinyals) sobre los avances recientes del deep learning, desde la clasificación de imágenes con redes convolucionales hasta el procesamiento de secuencias. Explica las redes neuronales, el entrenamiento por gradiente estocástico, los modelos recurrentes (RNN y LSTM), la traducción con sequence to sequence y los mecanismos de atención. Cierra con ejemplos de aprendizaje de algoritmos y una ronda de preguntas.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** deep learning como mapeo X→Y, stochastic gradient descent, redes convolucionales (CNN), neurona y función de activación ReLU, word embeddings, regla de la cadena para secuencias, RNN y LSTM, sequence to sequence, image captioning, attention (content-based), perplexity, aprendizaje por refuerzo en Atari y Go

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=UAq961jQjYg) | **Presentación del orador y su trayectoria** | Se presenta el orador, su formación en Barcelona, Berkeley y Google Brain, y el contexto del tema. |
| [04:50](https://www.youtube.com/watch?v=UAq961jQjYg&t=290s) | **Deep learning como mapeo de X a Y** | Se explica el aprendizaje supervisado como una función que se ajusta minimizando una pérdida sobre un conjunto de entrenamiento. |
| [07:27](https://www.youtube.com/watch?v=UAq961jQjYg&t=447s) | **ImageNet, CNNs y aplicaciones visuales** | Se muestran la competencia ImageNet, arquitecturas como Inception, y aplicaciones como búsqueda en Google Photos y arte generado con redes. |
| [14:11](https://www.youtube.com/watch?v=UAq961jQjYg&t=851s) | **Aprendizaje por refuerzo: Atari y AlphaGo** | Se describe cómo un agente aprende a jugar videojuegos desde píxeles y cómo un sistema con redes neuronales logra jugar Go a nivel de jugador profesional. |
| [16:17](https://www.youtube.com/watch?v=UAq961jQjYg&t=977s) | **Qué es una neurona y una red profunda** | Se define la neurona como combinación lineal con no linealidad y cómo la composición de capas permite representar funciones complejas. |
| [19:26](https://www.youtube.com/watch?v=UAq961jQjYg&t=1166s) | **Entrenamiento: SGD, no convexidad y mínimos locales** | Se discuten el gradiente estocástico, la dificultad de la optimización no convexa en alta dimensión y por qué los mínimos locales no son tan problemáticos en la práctica. |
| [25:08](https://www.youtube.com/watch?v=UAq961jQjYg&t=1508s) | **Representación de palabras con embeddings** | Se presenta el paso de one-hot encoding a vectores densos y ejemplos de relaciones semánticas aprendidas como analogías. |
| [28:47](https://www.youtube.com/watch?v=UAq961jQjYg&t=1727s) | **Modelado de secuencias con la regla de la cadena** | Se muestra cómo la regla de la cadena permite modelar distribuciones conjuntas de secuencias sin supuestos de independencia y evitar la explosión combinatoria de los n-gramas. |
| [31:24](https://www.youtube.com/watch?v=UAq961jQjYg&t=1884s) | **Redes recurrentes y LSTM para modelar lenguaje** | Se explica la RNN como modelo de lenguaje y la LSTM con su estado de memoria, que mitiga el problema de los gradientes que explotan o desaparecen. |
| [39:46](https://www.youtube.com/watch?v=UAq961jQjYg&t=2386s) | **Sequence to sequence para traducción automática** | Se describe un encoder recurrente que resume la oración de entrada y un decoder que genera la traducción, con búsqueda por haces en inferencia. |
| [44:27](https://www.youtube.com/watch?v=UAq961jQjYg&t=2667s) | **Image captioning y diálogo con seq2seq** | Se muestra cómo el mismo esquema genera descripciones de imágenes a partir de features de una CNN y se aplica a respuestas automáticas en conversaciones y emails. |
| [52:52](https://www.youtube.com/watch?v=UAq961jQjYg&t=3172s) | **Mecanismos de atención y memoria** | Se explica la atención basada en contenido, que lee de una memoria de estados de entrada en lugar de comprimir todo en un vector fijo, y ejemplos de alineación aprendida. |
| [56:28](https://www.youtube.com/watch?v=UAq961jQjYg&t=3388s) | **Aprendizaje de algoritmos y problemas abiertos** | Se presenta el experimento de aprender el problema del viajante con redes que usan atención y se listan los desafíos abiertos como aprendizaje no supervisado y eficiencia de datos. |
| [1:00:40](https://www.youtube.com/watch?v=UAq961jQjYg&t=3640s) | **Preguntas sobre perplexity, Shannon y evaluación** | Se discute cómo comparar el desempeño de los modelos de lenguaje con humanos y con el test de Shannon, y los límites de la perplexity como métrica. |
| [1:04:16](https://www.youtube.com/watch?v=UAq961jQjYg&t=3856s) | **Preguntas sobre garantías, estado del seq2seq y atención** | Se responde que las redes no ofrecen garantías de optimalidad como los algoritmos clásicos, que el vector de estado debe ser grande para traducir oraciones largas, y que la atención escala en complejidad pero no en número de parámetros. |
| [1:14:19](https://www.youtube.com/watch?v=UAq961jQjYg&t=4459s) | **Preguntas sobre capacidad de representación y profundidad** | Se analizan el teorema de aproximación universal, la ventaja teórica de redes más profundas y las preguntas abiertas sobre inicialización y entrenamiento de modelos profundos. |

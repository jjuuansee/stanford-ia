# Stanford Robotics Seminar ENGR319 | Autumn 2025 | Embodied Foundation Models

**Videos sueltos de IA** · Clase 19 de 98 · 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=5uWtpDON7Vs)

## Resumen

La charla presenta el trabajo de robots cuadrúpedos entre ETH Zurich, UC Berkeley y Stanford hacia modelos fundacionales embodied. Recorre el aprendizaje por refuerzo para locomoción, la diversidad de entornos y datos, la adaptación en tiempo real y el uso de modelos de visión-lenguaje y LLMs para navegación y tareas abiertas. Cierra con preguntas sobre las diferencias entre locomoción y manipulación.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** Autonomía y movilidad de robots, Locomoción con RL, Políticas de control y PD controllers, Sim-to-real transfer, Diversidad de entornos de simulación, Gaussian splats para escenas 3D, Traversability de terrenos, Adaptación online con visión, Modelos de visión-lenguaje para navegación, Fine-tuning de LLMs embodied, Control por posición vs fuerza, Simulación de fuerzas en manipulación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5uWtpDON7Vs) | **Introducción: movilidad y autonomía de robots** | Se presenta una categorización de robots según movilidad y autonomía, desde brazos industriales hasta robots de exploración. |
| [01:44](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=104s) | **Definición de autonomía y navegación hacia un objetivo** | Se define autonomía como percibir, entender y actuar, y se ejemplifica la navegación como encontrar un camino seguro a una meta. |
| [02:14](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=134s) | **Locomoción cuadrúpeda: de MPC a RL** | Se compara la locomoción basada en control predictivo con los sistemas actuales controlados por políticas de reinforcement learning. |
| [03:15](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=195s) | **Primer on RL para locomoción y sim-to-real** | Se explica cómo una política produce comandos de motor, controladores PD, simulación, recompensas y transferencia al robot real. |
| [04:49](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=289s) | **Ejemplo de seguimiento de velocidad y ejes de la charla** | Se muestra un robot en Stanford siguiendo comandos de velocidad y se introducen diversidad, abstracciones y generalización. |
| [05:50](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=350s) | **Diversidad: fallas fuera del dominio de entrenamiento** | Se argumenta que las políticas fallan al cambiar el dominio de entrenamiento y se propone estudiar cuándo fallan los robots. |
| [06:22](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=382s) | **Despliegues en cuevas y montañas con dataset abierto** | Se describe la recolección de datos con sensores en Suiza, desde cuevas hasta montañas de 3000 metros, y el dataset público resultante. |
| [08:25](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=505s) | **Limitaciones de las simulaciones actuales** | Se critican los terrenos generados con heurísticas y las observaciones solo geométricas, que no reflejan el mundo real. |
| [09:26](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=566s) | **GaussChim: locomoción visual desde RGB** | Se presenta un robot que aprende a subir escaleras usando solo imágenes RGB, con renderizado rápido, física precisa y assets diversos. |
| [10:59](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=659s) | **Generación de escenas con modelos de video** | Se explica cómo obtener assets desde escaneos, datasets y modelos de video, y reconstruirlos en 3D con splats y geometría. |
| [12:34](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=754s) | **Escenas generadas y biblioteca de assets 3D** | Se muestran escenarios visuales generados, como robots en la Luna o Marte, y la biblioteca de miles de splats para investigación. |
| [13:38](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=818s) | **Adaptación de políticas mediante estimación de traversability** | Se define una métrica de facilidad de tránsito a partir de la diferencia entre velocidad comandada y alcanzada. |
| [15:11](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=911s) | **Clasificador de traversability aprendido en línea** | Una red se entrena durante la misión para predecir desde imágenes qué terrenos son transitables, pasando de incertidumbre a navegación autónoma. |
| [16:13](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=973s) | **Adaptación rápida y uso de visión para navegar** | Se muestra que el robot aprende en pocos pasos a reconocer superficies peligrosas como un piso naranja, y que la visión detecta obstáculos que los sensores geométricos no ven, como vidrio. |
| [17:15](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1035s) | **Abstracciones: modelos de visión-lenguaje para trazar caminos** | Se plantea la navegación como pregunta visual, pidiendo a un modelo dibujar una traza en la imagen para cumplir una tarea. |
| [18:49](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1129s) | **Benchmark de humanos frente a modelos de lenguaje** | Se describe el dataset anotado con más de 3000 trazas y se muestra que los modelos fallan de forma uniforme frente a los humanos, sobre todo al identificar la meta. |
| [20:23](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1223s) | **Proyecto TIAMAT: de LLM a modelo embodied** | Se presenta el proyecto de múltiples universidades que transfiere modelos imprecisos a tecnologías autónomas mediante abstracciones. |
| [21:27](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1287s) | **Desafío de navegación abierta con instrucciones en lenguaje** | Se describen tareas complejas en lenguaje natural sobre gemelos digitales que el robot debe cumplir sin conocer el objetivo de antemano. |
| [22:30](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1350s) | **Arquitectura de fine-tuning en lazo cerrado** | Se explica cómo un LLM recibe descripciones de tarea y entorno, tokens latentes de políticas de locomoción y señales del simulador para elegir comportamientos. |
| [23:31](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1411s) | **Resumen de la charla** | Se repasan los avances en diversidad, adaptación online, uso de abstracciones y generalización hacia tareas open-world. |
| [24:34](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1474s) | **Pregunta sobre aplicar las ideas a manipulación** | Se plantea trasladar el enfoque sim-to-real de locomoción a manipulación con dedos y manos que tocan objetos. |
| [26:38](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1598s) | **Diferencias de fuerzas entre locomoción y manipulación** | Se explica que en manipulación las fuerzas de contacto importan mucho más y que el espacio de soluciones es más estrecho que en locomoción. |
| [28:12](https://www.youtube.com/watch?v=5uWtpDON7Vs&t=1692s) | **Control por posición frente a control por fuerza en RL** | Se justifica usar control de posición para facilitar la exploración en RL, porque el control por fuerza complica compensar la gravedad y empeora el desempeño. |

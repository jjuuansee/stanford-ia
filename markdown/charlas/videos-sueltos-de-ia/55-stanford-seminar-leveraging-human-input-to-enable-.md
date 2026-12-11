# Stanford Seminar - Leveraging Human Input to Enable Robust AI Systems, Daniel S. Brown

**Videos sueltos de IA** · Clase 55 de 98 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=XEiXd1-oJ1o)

## Resumen

La charla de Daniel Brown presenta cómo aprender funciones de recompensa a partir de input humano, incluyendo demostraciones rankeadas, para que los sistemas de IA se comporten como las personas quieren. Explica cómo estimar la incertidumbre sobre esas recompensas, cómo ser robusto frente a ella con enfoques de riesgo como CVaR y BROIL, y cómo pedir ayuda de forma activa en robots reales. Cierra con direcciones futuras y una ronda de preguntas del público.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** value alignment, inverse reinforcement learning, behavioral cloning, T-REX (trajectory-ranked reward extrapolation), Bayesian REX, posterior sobre funciones de recompensa, reward hacking, CVaR (conditional value at risk), BROIL (Bayesian robust optimization for imitation learning), ThriftyDAgger, interactive imitation learning, MCMC

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XEiXd1-oJ1o) | **Motivación: IA en el mundo real y objetivos mal definidos** | Se plantea que los sistemas de IA y robots ya interactúan con personas, y que objetivos que parecen simples como clasificar o agarrar objetos son difíciles de especificar. |
| [04:20](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=260s) | **Robustez, value alignment y plan de la charla** | Se define robustez como comportamiento aceptable ante incertidumbre y se presentan los tres desafíos: estimar incertidumbre, ser robusto a ella y reducirla con consultas activas. |
| [07:26](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=446s) | **Reward engineering e inverse reinforcement learning** | Se explica que escribir funciones de recompensa es difícil, que mostrar suele ser más fácil que describir, y que inverse RL busca la recompensa que explica el comportamiento humano. |
| [08:58](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=538s) | **Behavioral cloning y sus límites en asistencia física** | Se muestra con un ejemplo de alimentación asistida que copiar movimientos falla cuando la situación cambia, mientras que aprender una recompensa permite generalizar. |
| [10:31](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=631s) | **T-REX: aprender recompensas desde demostraciones rankeadas** | Se presenta T-REX, que convierte el aprendizaje de recompensas en un problema de clasificación supervisada sobre pares de trayectorias y permite superar al demostrador. |
| [16:14](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=974s) | **Reward hacking y necesidad de modelar incertidumbre** | Se muestran casos de Ms. Pac-Man y un juego espacial donde el agente explota correlaciones espurias, lo que motiva pasar de una estimación puntual a una distribución posterior sobre recompensas. |
| [17:46](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=1066s) | **Bayes para aprender recompensas: posterior y likelihood** | Se introduce el enfoque bayesiano para inferir la distribución posterior de funciones de recompensa y se explica por qué el cálculo de la likelihood basada en Q-values es intratable. |
| [19:19](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=1159s) | **Bayesian REX: embeddings latentes y likelihood por preferencias** | Se propone preentrenar un espacio latente de baja dimensión con pérdidas auxiliares y usar una likelihood basada en preferencias y productos punto para evitar correr RL en cada evaluación. |
| [22:57](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=1377s) | **Muestreo MCMC rápido y resultados en Atari** | Se muestra que se generan miles de muestras de recompensas en minutos en una laptop, y que el método supera a behavioral cloning, GAIL y T-REX en Atari. |
| [26:34](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=1594s) | **Riesgo y robustez: CVaR y BROIL** | Se argumenta que conviene optimizar el peor caso y no sólo el valor esperado, usando conditional value at risk para optimizar el desempeño frente a una distribución de recompensas. |
| [31:15](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=1875s) | **Robustez multiobjetivo y alineación con varias personas** | En el juego Atari Boxing, BROIL supera a los demás métodos al balancear objetivos en conflicto, y se propone extenderlo a preferencias de múltiples personas. |
| [32:46](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=1966s) | **Pedir ayuda: ThriftyDAgger y estados novedosos o riesgosos** | Se describe un método que pide intervención humana cuando el estado es novedoso o de alto riesgo, y se muestra su ejecución en una tarea de inserción de arandela. |
| [38:58](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=2338s) | **Escalado a manipulación deformable con consultas activas** | Se muestra una tarea larga de anudado de cuerda con un robot quirúrgico, donde las consultas activas logran ejecuciones autónomas que el behavioral cloning no logra. |
| [40:01](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=2401s) | **Estudio de usuario: carga del supervisor en flotas de robots** | Se presentan resultados de un experimento con 10 personas que supervisan tres robots, donde ThriftyDAgger reduce intervenciones, frustración y demanda mental. |
| [43:09](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=2589s) | **Direcciones futuras: incertidumbre y feedback multimodal** | Se propone modelar incertidumbre sobre dinámicas, objetos y racionalidad humana, y combinar lenguaje, correcciones, gestos y mirada como fuentes de feedback. |
| [44:41](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=2681s) | **Interpretabilidad, machine teaching y verificación de alineación** | Se muestran técnicas para ver qué aprendió una red en Atari y se propone diseñar demostraciones informativas y tests para verificar la alineación de sistemas de IA. |
| [48:50](https://www.youtube.com/watch?v=XEiXd1-oJ1o&t=2930s) | **Preguntas del público: demostraciones, riesgo y terceros** | Se discute cómo superar al demostrador, cómo se usan demostraciones pedagógicas y rankings, cómo calibrar la aversión al riesgo y cómo evitar daños a terceros con recompensas en conflicto. |

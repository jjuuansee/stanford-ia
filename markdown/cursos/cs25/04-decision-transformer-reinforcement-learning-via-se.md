# Decision Transformer: Reinforcement Learning via Sequence Modeling

**CS25 — Transformers United** · Clase 4 de 50 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=w4Bw8WYL8Ps)

## Resumen

La charla presenta Decision Transformer, un método que plantea el aprendizaje por refuerzo offline como un problema de modelado de secuencias con un transformer causal. El modelo se entrena con pérdidas supervisadas sobre trayectorias condicionadas por el return-to-go y se evalúa en benchmarks como Atari, MuJoCo y Key-To-Door. La idea es evitar los objetivos de programación dinámica para lograr un entrenamiento más estable y aprovechar secuencias largas para el credit assignment.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Decision Transformer, Offline RL, Returns-to-go, Transformer causal (estilo GPT), Context length K, Return conditioning, Behavioral cloning, Percent BC, CQL (Conservative Q-Learning), Credit assignment, Recompensas sparse, No-Markovianidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=w4Bw8WYL8Ps) | **Motivación: de la percepción a la toma de decisiones** | Se explica por qué los transformers escalan bien en percepción y la pregunta de llevar esa estabilidad al aprendizaje por refuerzo. |
| [03:21](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=201s) | **Fundamentos de RL y offline RL** | Se define el aprendizaje por refuerzo como búsqueda de una política que maximiza el retorno acumulado y se explica el setting offline, con logs de interacciones en lugar de exploración activa. |
| [05:26](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=326s) | **Escala, estabilidad y elección de offline RL** | Se comparan los LLMs con las redes de RL profundo en tamaño y estabilidad, y se discute por qué se eligió offline RL frente a online RL como primer paso. |
| [11:21](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=681s) | **Trayectorias, returns-to-go y context K** | Se presenta la representación de los datos como secuencias de estados, acciones y returns-to-go, y se define el hiperparámetro K de longitud de contexto. |
| [15:35](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=935s) | **Tokenización por timestep y suma de embeddings** | Cada timestep agrupa tres tokens (retorno, estado y acción), se suman los embeddings junto con la posición y se predice la acción desde la salida correspondiente. |
| [18:39](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1119s) | **No-Markovianidad y observabilidad parcial** | Se discute por qué mirar historia ayuda cuando hay observaciones incompletas y cómo influye el discount factor en problemas de horizonte infinito. |
| [21:52](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1312s) | **Datos offline y entrenamiento supervisado** | Se explica de qué políticas salen los datos de los benchmarks offline y que el entrenamiento se reduce a predecir acciones con MSE o cross-entropy, más estable que Bellman. |
| [24:30](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1470s) | **Inferencia: rollout con target return** | Se describe la generación autoregresiva en evaluación, fijando el return objetivo cerca del experto y discutiendo cómo elegirlo y si puede hacerse un curriculum. |
| [28:44](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1724s) | **RL como inferencia probabilística** | Se conecta el método con RL visto como inferencia probabilística, donde el return condicionado funciona como variable de optimalidad. |
| [32:31](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1951s) | **Resultados de offline RL en Atari, Gym y Key-To-Door** | Se presentan los benchmarks donde Decision Transformer compite con Q-learning offline, con ventaja en tareas que requieren credit assignment de largo plazo. |
| [34:39](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2079s) | **Retorno objetivo frente a retorno obtenido** | Se muestra qué tan bien el modelo alcanza el retorno pedido, incluido el caso de extrapolación en Seaquest y la saturación con objetivos muy altos. |
| [41:43](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2503s) | **Return conditioning como multitask y memorización** | Se debate si cambiar el return-to-go equivale a multitarea y si el modelo sólo memoriza, con el argumento de que el estado inicial y la dinámica cambian en test. |
| [44:20](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2660s) | **Tiempo de entrenamiento y baseline Percent BC** | Se estima el costo de entrenamiento y se introduce Percent BC, que imita sólo el porcentaje superior de trayectorias y resulta una baseline fuerte. |
| [48:06](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2886s) | **CQL, stitching de trayectorias y datos escasos** | Se compara con CQL, se propone que el modelo puede combinar segmentos buenos de trayectorias distintas y se muestra que gana con pocos datos en Atari. |
| [52:21](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3141s) | **Recompensas sparse y credit assignment** | Se muestra que el método degrada poco con recompensas esparsas, a diferencia de CQL, y se discute por qué la diferencia es menor al entrenar offline. |
| [58:43](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3523s) | **Key-To-Door y Decision Transformer como crítico** | Se describe el entorno de tres fases que exige recordar la llave y se muestra que el modelo, al predecir recompensas, actúa como crítico y refleja la probabilidad de éxito. |
| [1:06:40](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4000s) | **Predicción conjunta de acciones y recompensas** | Se comenta si predecir acciones y recompensas juntas mejora el desempeño, con experimentos preliminares sin ganancias y una referencia a Trajectory Transformer. |
| [1:11:30](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4290s) | **Trabajo futuro: multimodalidad, multitarea y multiagente** | Se resumen las contribuciones y se proponen extensiones hacia inputs multimodales, metas visuales o en lenguaje natural y escenarios multiagente parcialmente observables. |
| [1:12:06](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4326s) | **Preguntas finales: exploración, discount factor y Q-learning** | En la ronda final se discute por qué la exploración es el principal cuello de botella, si el gamma puede aprenderse y si se pueden combinar objetivos tipo Q-learning con el transformer. |

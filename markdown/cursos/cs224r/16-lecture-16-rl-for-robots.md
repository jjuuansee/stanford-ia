# Lecture 16: RL for Robots

**CS224R — Deep Reinforcement Learning** · Clase 16 de 19 · 1 h 05 min · [Ver en YouTube](https://www.youtube.com/watch?v=rbaWQQLrzl0)

## Resumen

Clase sobre aprendizaje por refuerzo autónomo para robots: por qué el RL tradicional depende de resets humanos entre episodios y cómo eliminarlos. Se presentan algoritmos reset-free (forward-backward RL, MEDAL, práctica multitarea con task proposers) y el setting de single-life RL, donde el agente debe adaptarse durante el despliegue sin resets.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** autonomous RL, reset-free learning, episodic vs non-episodic, deployed policy evaluation, continuing policy evaluation, forward-backward RL, MEDAL, discriminator como reward, task proposer, single-life RL, drift de estados, safety constraints

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rbaWQQLrzl0) | **Introducción a la clase y objetivos** | Se presenta el tema de autonomía en RL para robots y el plan de la clase, incluyendo el guest lecture de sim to real del miércoles. |
| [01:06](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=66s) | **El problema de los resets en RL real** | El RL tradicional asume que el agente vuelve mágicamente al estado inicial entre intentos, lo que en robots físicos requiere intervención humana, con ejemplos de navegación, grasping y manipulación. |
| [07:25](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=445s) | **Ejemplos reales y definición del objetivo** | Videos de humanos reseteando robots, y la idea de aprender sin resets o con resets muy infrecuentes (episodios más largos). |
| [09:35](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=575s) | **Evaluación: deployed vs continuing policy** | Se distinguen medir la calidad de la política aprendida al desplegarla y medir el reward promedio durante toda la vida del agente, con sus fórmulas. |
| [16:03](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=963s) | **Por qué falla aumentar la longitud del episodio** | Con SAC y episodios más largos el desempeño empeora por drift fuera de los estados buenos y por colapso de la distribución del replay buffer cerca del goal. |
| [22:31](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=1351s) | **Forward-backward RL** | Se aprende una política forward que hace la tarea y una backward que la deshace, usando dos funciones de reward y sin resets. |
| [28:24](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=1704s) | **MEDAL: resetear hacia estados del experto** | La política backward vuelve a estados de las demostraciones usando un discriminador como reward, evitando drift y colapso de distribución. |
| [35:21](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=2121s) | **Benchmark EARL y resultados** | Se comparan SAC, oráculo y algoritmos reset-free en EARL, y se muestran corridas en robots reales y desafíos de dificultad desbalanceada entre forward y backward. |
| [42:13](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=2533s) | **Práctica multitarea con grafo de tareas** | En lugar de forward y backward, el agente practica distintas tareas según el estado, con una política multitarea condicionada y un proponedor de tareas. |
| [48:41](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=2921s) | **Cómo elegir tareas: grafos, VLMs y goals** | Se discuten grafos predefinidos versus proponer tareas con un VLM, generar imágenes objetivo con un modelo de difusión, y la diferencia con aprendizaje jerárquico. |
| [53:27](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=3207s) | **Single-life RL: adaptarse al desplegar** | Se plantea el setting donde tras entrenar el agente tiene una sola vida para recuperarse de errores y adaptarse a situaciones fuera de distribución sin resets. |
| [56:41](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=3401s) | **Fine-tuning online y ideas para recuperarse** | El fine-tuning con RL se queda atascado; se proponen guiar al agente hacia estados familiares, adaptar en espacio de skills de alto nivel y usar LLMs con sentido común. |
| [1:02:57](https://www.youtube.com/watch?v=rbaWQQLrzl0&t=3777s) | **Seguridad y VLMs al navegar** | Preguntas sobre safety constraints, políticas de recuperación y uso de VLMs para estrategias de alto nivel, más el resumen final de la clase. |

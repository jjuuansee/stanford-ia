# Stanford Webinar - The Frontier of Deep Learning for Robotics, Chelsea Finn

**Artificial Intelligence 2023** · Clase 3 de 4 · 51 min · [Ver en YouTube](https://www.youtube.com/watch?v=yGgO4PAnj6o)

## Resumen

Chelsea Finn presenta su investigación sobre deep learning para robótica, enfocada en cómo lograr que los robots generalicen a tareas y entornos nuevos. Propone dos caminos complementarios: entrenar con datos más amplios y diversos, y permitir que el robot se adapte con poca experiencia en el momento del despliegue. Cierra con preguntas del público sobre datos compartidos, teleoperación de bajo costo y recursos para empezar en el campo.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** Generalización en robótica, Políticas condicionadas por lenguaje, Teleoperación con VR, Robotics Transformer (RT), Escalado de datos robóticos, Compartir datos y modelos preentrenados, Fine-tuning con datos del nuevo entorno, Single-life reinforcement learning, Aprendizaje sin resets, Recuperación de estados fuera de distribución, Teleoperación de bajo costo, Entrenamiento end-to-end

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yGgO4PAnj6o) | **Presentación de la oradora y del webinar** | Se presenta a Chelsea Finn, su laboratorio Iris en Stanford y sus cursos de deep learning y meta-learning. |
| [01:13](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=73s) | **Qué pueden hacer hoy los robots y sus límites** | Se muestran demostraciones impresionantes de robots, pero con comportamientos especializados en entornos controlados que fallan si cambian las condiciones. |
| [03:17](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=197s) | **Generalización: más datos y adaptación en test time** | Se plantean dos ingredientes: entrenar con datasets más grandes y diversos, y permitir que el robot se adapte con poca experiencia en situaciones nuevas. |
| [05:22](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=322s) | **Entrenar un robot en 100 tareas con datos teleoperados** | Se describe la recolección de demostraciones por VR y una política que recibe imagen RGB e instrucción en lenguaje para producir la pose del gripper. |
| [10:01](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=601s) | **Resultados en tareas no vistas y cuellos de botella** | Se evalúan 28 tareas retenidas con tasa de éxito promedio de 32%, y se concluye que el principal cuello de botella es el control del brazo. |
| [13:38](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=818s) | **Escalado a más de 700 tareas con arquitectura RT** | Se presenta una arquitectura basada en Transformers con tokenización de entradas y salidas, que supera a modelos previos al escalar con 130.000 episodios. |
| [17:15](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=1035s) | **Compartir datos y modelos preentrenados entre instituciones** | Se critica que cada proyecto recolecte datos nuevos y se propone un esfuerzo comunitario con hogares reales y una plataforma de robot común. |
| [20:54](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=1254s) | **Adaptación a cambios de entorno en agarre con fine-tuning** | Con solo 800 intentos en el nuevo entorno y fine-tuning de una función Q, la tasa de éxito sube de cifras bajas a cerca de 98%. |
| [24:32](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=1472s) | **Aprendizaje por refuerzo con una sola vida** | Se define el problema de adaptarse en un solo episodio sin resets humanos y se propone priorizar estados del dato previo ponderados por su valor. |
| [32:55](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=1975s) | **Teleoperación de bajo costo para manipulación fina** | Se presenta un sistema de cuatro brazos de menos de 20 mil dólares capaz de tareas delicadas como desenvolver un caramelo o plegar una prenda. |
| [36:02](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=2162s) | **Preguntas sobre datos, percepción y reutilización** | Se explica el aprendizaje end-to-end de la percepción, las ventajas de los datos RGB y la dificultad de compartir datos entre distintos controles y hardware. |
| [41:47](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=2507s) | **Preguntas sobre tareas finas y reacción rápida** | Se discuten los avances en tareas delicadas, los desafíos de reaccionar rápido y la cantidad de datos necesaria para tareas como abrir un caramelo. |
| [46:58](https://www.youtube.com/watch?v=yGgO4PAnj6o&t=2818s) | **Consejos para empezar y recursos para aprender** | Se recomienda empezar con robótica accesible, estudiar reinforcement learning y consultar simuladores como MuJoCo, podcasts y conferencias como RSS y CoRL. |

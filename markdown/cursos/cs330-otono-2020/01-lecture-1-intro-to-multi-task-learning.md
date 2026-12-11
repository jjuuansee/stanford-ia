# Lecture 1 - Intro to Multi-Task Learning

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 1 de 14 · 42 min · [Ver en YouTube](https://www.youtube.com/watch?v=0KWT9wIYoF8)

## Resumen

Primera clase del curso CS330 de Stanford (otoño 2020), con la presentación del programa y la motivación de estudiar multi-task learning y meta-learning. Se argumenta por qué los sistemas especialistas no alcanzan para robots y otras aplicaciones con pocos datos, se introduce few-shot learning y se formalizan los dos problemas centrales del curso, cerrando con preguntas sobre la diferencia entre meta-learning y transfer learning.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Multi-task learning, Meta-learning, Few-shot learning, Transfer learning vs. meta-learning, Fine-tuning, Definición de tarea (dataset + loss function), Estructura compartida entre tareas, Long tail de datos, Sistemas especialistas vs. generalistas, Reinforcement learning desde cero con robots, Deep learning end-to-end, AlexNet y features diseñadas a mano

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0KWT9wIYoF8) | **Bienvenida y presentación de los instructores** | Chelsea y Karol se presentan, y Karol comenta su trayectoria y el rol que tendrá en algunas clases. |
| [02:40](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=160s) | **Plan del curso, casos de estudio y temas excluidos** | Se presentan los casos de estudio, el recorrido de temas (multitarea, meta-learning, RL) y se aclara que AutoML queda afuera. |
| [05:19](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=319s) | **Motivación: agentes generalistas y robots en el mundo real** | Se muestra el trabajo del laboratorio con robots que aprenden habilidades diversas y por qué la robótica exige generalización. |
| [07:22](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=442s) | **Robots aprendiendo por RL desde cero y sus límites** | Se describen experimentos de RL con visión end-to-end y el problema de que cada tarea y entorno requiere entrenar desde cero con supervisión humana intensiva. |
| [10:32](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=632s) | **Especialistas vs. generalistas y el aprendizaje humano** | Se contrasta la IA especialista, que resuelve una sola tarea, con el aprendizaje humano, que explora entornos ricos con poca supervisión. |
| [14:11](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=851s) | **Por qué deep learning: de features manuales a end-to-end** | Se explica cómo la visión por computadora pasó de pipelines diseñados a mano a redes entrenadas de punta a punta, con ejemplos como AlexNet y traducción automática. |
| [18:27](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=1107s) | **Cuándo el deep learning clásico no alcanza** | Se plantean escenarios con pocos datos, distribuciones de cola larga y necesidad de aprender algo nuevo rápidamente, donde multitarea y meta-learning son útiles. |
| [20:33](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=1233s) | **Quiz de few-shot learning: pinturas de Braque y Cezanne** | Se hace una pregunta de clasificación con seis ejemplos de entrenamiento para mostrar que los humanos aprovechan conocimiento previo para aprender con muy pocos datos. |
| [23:08](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=1388s) | **Qué es una tarea y el supuesto de estructura compartida** | Se define tarea como dataset más loss function y se argumenta que las tareas deben compartir estructura para que el aprendizaje conjunto sirva. |
| [25:51](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=1551s) | **Definiciones de multitarea y meta-learning** | Se enuncian informalmente los dos problemas centrales del curso y se discute que la multitarea puede reducirse a single-task sumando datasets y pérdidas, aunque a veces conviene algo más. |
| [28:27](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=1707s) | **Preguntas sobre transfer learning, fine-tuning y meta-learning** | Se responden preguntas sobre la diferencia entre transfer learning, que diseña reglas de transferencia como fine-tuning, y meta-learning, que optimiza explícitamente la transferibilidad. |
| [32:40](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=1960s) | **Antecedentes de los 90 y por qué estudiarlo ahora** | Se citan trabajos de Caruana, Thrun y Bengio de los años 90 y se muestran avances recientes en NLP, robótica y transferencia sim-to-real. |
| [34:15](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=2055s) | **Aplicaciones recientes en NLP, robótica y sim-to-real** | Se presentan ejemplos de traducción multilingüe, modelos multitarea tipo text-to-text, one-shot imitation learning y entrenamiento en simulación transferido a un quadcopter real. |
| [35:50](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=2150s) | **Crecimiento del interés y datos escasos en problemas reales** | Se muestran tendencias de búsquedas y citas, y se compara el volumen de datos de benchmarks masivos con los de problemas médicos y robóticos reales, para motivar la democratización del deep learning. |
| [37:28](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=2248s) | **Desafíos abiertos y disclaimer sobre el estado del campo** | Se aclara que muchas de las ideas del curso están en la frontera de la investigación y todavía tienen preguntas abiertas. |
| [38:30](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=2310s) | **Similitud entre tareas y dependencia de la representación** | Se responde que las tareas necesitan compartir estructura, se discute si puede medirse su similitud y por qué depende de la representación actual del modelo. |
| [41:14](https://www.youtube.com/watch?v=0KWT9wIYoF8&t=2474s) | **Pregunta sobre percepción por cámara y cierre de clase** | Se responde que muchos benchmarks de visión multitarea entrenan un solo modelo para segmentar, detectar y predecir normales, y se anuncia que la próxima clase cubrirá los fundamentos de multitarea y transfer. |

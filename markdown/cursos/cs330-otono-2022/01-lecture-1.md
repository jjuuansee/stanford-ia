# Lecture 1

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 1 de 17 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=bkVCAk9Nsss)

## Resumen

Primera clase del curso CS330 de Stanford, dictada por Chelsea Finn, que presenta la logística, los objetivos y el temario. Después explica por qué importan el multi-task learning y el meta-learning: los sistemas especialistas requieren mucho supervisión y no generalizan, mientras que los datos escasos, el long tail y el few-shot learning motivan enfoques más generales.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Multi-task learning, Meta-learning, Transfer learning, Few-shot learning, Pre-training y fine-tuning, Especialistas vs. generalistas, Long tail de datos, Estructura compartida entre tareas, Aprendizaje por refuerzo en robótica, End-to-end deep learning, Modelos multimodales (Flamingo, Gato), Datos sintéticos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bkVCAk9Nsss) | **Presentación y canales de consulta del curso** | Chelsea presenta el curso y al equipo docente, y explica cómo hacer preguntas por Ed, el mailing list, office hours y los recursos del sitio. |
| [02:41](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=161s) | **Objetivos, temario y cambios respecto a ediciones previas** | Se describen los tres objetivos del curso, los temas nuevos como few-shot learning con pre-training no supervisado y domain adaptation, y la decisión de quitar el contenido de reinforcement learning. |
| [07:56](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=476s) | **Prerequisitos, PyTorch y estructura de las tareas** | Se piden bases de ML tipo CS229, se explica que todas las tareas usan PyTorch y se detalla el peso de cada homework, la tarea optativa y la política de late days. |
| [11:06](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=666s) | **Proyecto final, grupos y primeros pasos** | Se explica que el proyecto es de investigación, puede hacerse en grupos de 1 a 3 personas, tiene una sesión de posters y que la tarea 0 ya está publicada. |
| [14:56](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=896s) | **Motivación: robots que aprenden tareas con RL** | Chelsea cuenta su trabajo con robots que aprenden por prueba y error, primero sin visión y luego con políticas de redes neuronales que usan imágenes, y las limitaciones de entrenar una tarea a la vez. |
| [20:44](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=1244s) | **Especialistas vs. generalistas y pre-training** | Se contrasta entrenar sistemas para una sola tarea con entrenar generalistas que sirven como inicialización, y se discute cómo diseñar tareas de pre-training en robótica frente a NLP. |
| [28:40](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=1720s) | **Del feature engineering al deep learning end-to-end** | Se muestra cómo los modelos end-to-end como AlexNet y GNMT superaron a los pipelines de features diseñados a mano en visión por computadora y traducción automática. |
| [31:46](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=1906s) | **Datos escasos, long tail y few-shot learning** | Se argumenta por qué el deep learning estándar falla con pocos datos, distribuciones con long tail y nuevas situaciones, y se hace una demo de few-shot con pinturas de Braque y Cézanne. |
| [37:39](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=2259s) | **Por qué ahora: ideas antiguas y datos grandes** | Se muestran papers de los años 90 que ya proponían multi-task y meta-learning, y se aclara que estos métodos aportan más cuando el dataset es chico o hay distribution shift. |
| [40:20](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=2420s) | **Ejemplos: Flamingo y feedback educativo automático** | Se presenta Flamingo, un modelo que aprende tareas de visión y lenguaje con pocos ejemplos, y el caso de feedback a soluciones de Code in Place con meta-learning, evaluado con un test A/B. |
| [45:38](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=2738s) | **Preguntas sobre objetivos múltiples y aplicaciones recientes** | Se responde sobre multi-objective learning y streaming, se compara few-shot prompting con few-shot learning, y se mencionan traducción con 102 idiomas y el agente generalista Gato. |
| [50:29](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=3029s) | **Interpretabilidad y one-shot imitation learning** | Se discute cómo evaluar qué aprenden los modelos multitarea a partir de su comportamiento en tareas nuevas, y se explica cómo el aprendizaje previo resuelve la intención ambigua en one-shot imitation. |
| [54:38](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=3278s) | **Datos escasos, utilidad entre tareas y datos sintéticos** | Se comparan datasets grandes con datasets chicos de salud y robótica, se plantea cuantificar cuánto sirve una tarea para otra como problema abierto y se evalúa generar datos con modelos generativos. |
| [59:57](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=3597s) | **Qué es una tarea de ML y estructura compartida** | Se define informalmente una tarea como dataset más función de pérdida, y se argumenta que casi todas las tareas reales comparten estructura, lo que hace útil entrenar en conjunto. |
| [1:04:11](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=3851s) | **Modalidades distintas y casos sin estructura compartida** | Se analiza si Gato aprende estructura común entre texto e imágenes, se usan grafos bayesianos para pensar la dependencia entre tareas y se discute qué pasa cuando las tareas son independientes. |
| [1:08:52](https://www.youtube.com/watch?v=bkVCAk9Nsss&t=4132s) | **Multitarea vs. transfer: definiciones formales y cierre** | Se definen el problema de multi-task learning, el de transfer y meta-learning, y se explica que el curso se enfocará en aprender tareas nuevas, cerrando con recordatorios sobre la tarea 0 y los grupos del proyecto. |

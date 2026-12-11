# Deep Learning by Prediction: Intro

**CS312 — Deep Learning Alchemy** · Clase 1 de 12 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=JLcCYvUawsM)

## Resumen

Primera clase del curso CS312 "Deep Learning Alchemy" de Stanford. Tatsu y Suhas argumentan que la teoría clásica de ML no explica el deep learning real y proponen enseñarlo a fuerza de quizzes de predicción sobre experimentos. Explican la logística del curso (assignments, quizzes, tutorials) y el setup experimental: pretraining de un language model chico, con experimentos de ejemplo y un quiz de muestra.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** alchemy, bias-variance y double descent, prediction quizzes, world model del deep learning, pretraining, validation loss, cross-entropy, learning rate sweep, residual connections, prenorm, scaling laws, modelo organismo (small LM)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JLcCYvUawsM) | **Presentación del equipo docente** | Los instructores y el staff se presentan y avisan que la clase se graba y se sube a YouTube. |
| [02:11](https://www.youtube.com/watch?v=JLcCYvUawsM&t=131s) | **Por qué el deep learning es misterioso** | Se muestra que la intuición clásica (bias-variance, double descent, gradient descent en cuadráticas) no describe cómo funciona realmente el deep learning. |
| [06:52](https://www.youtube.com/watch?v=JLcCYvUawsM&t=412s) | **Abrazar la alchemy** | Se recuerda la charla de Ali Rahimi y el paper de GLU para justificar un enfoque empírico en lugar de teoría, convergencia o proyectos. |
| [09:30](https://www.youtube.com/watch?v=JLcCYvUawsM&t=570s) | **Aprender por quizzes de predicción** | Se propone construir un world model del deep learning prediciendo loss y métricas internas, con ejemplo de residual connection extendida. |
| [11:33](https://www.youtube.com/watch?v=JLcCYvUawsM&t=693s) | **Por qué la predicción como pedagogía** | Se argumenta que la predicción es la forma de hacer ciencia antes de tener teoría y que el deep learning se trata como una caja negra. |
| [14:39](https://www.youtube.com/watch?v=JLcCYvUawsM&t=879s) | **Assignments y rol de Claude Code** | Siete assignments sobre un modelo organismo, con peso 0% en la nota, uso libre de AI, partial credit por citar y preguntas bonus. |
| [20:30](https://www.youtube.com/watch?v=JLcCYvUawsM&t=1230s) | **Estructura y calibración de los quizzes** | Quizzes cada 1,5 semanas con preguntas fáciles, medias y difíciles, diffs ejecutables, corrección automática y calibración de dificultad. |
| [25:45](https://www.youtube.com/watch?v=JLcCYvUawsM&t=1545s) | **Tutorials, compute y waitlist** | Tutorials en grupos chicos (15%), créditos de Modal, política contra uso para investigación y manejo de la waitlist. |
| [29:53](https://www.youtube.com/watch?v=JLcCYvUawsM&t=1793s) | **Para quién es el curso: pros y contras** | Se resumen ventajas (intuición, mastery sobre un modelo chico) y desventajas (curso nuevo, preguntas injustas, prerrequisitos como backprop). |
| [33:30](https://www.youtube.com/watch?v=JLcCYvUawsM&t=2010s) | **Pipeline de deep learning y alcance** | Se recorre el pipeline tarea-datos-entrenamiento-evaluación-despliegue y se acota la clase al entrenamiento, en particular pretraining. |
| [38:10](https://www.youtube.com/watch?v=JLcCYvUawsM&t=2290s) | **Por qué estudiar pretraining** | Validation loss limpio, experimentos a escala chica con scaling laws y entrenamiento desde cero lo hacen ideal para la clase. |
| [41:47](https://www.youtube.com/watch?v=JLcCYvUawsM&t=2507s) | **Setup experimental: objetivo, arquitectura y optimizador** | Modelo de 30M parámetros estilo Llama con cross-entropy autoregresiva, gradient descent con learning rate schedule y datos DCLM tokenizados. |
| [48:34](https://www.youtube.com/watch?v=JLcCYvUawsM&t=2914s) | **Primer experimento: sweep de learning rate** | Se barre el learning rate y se identifica que lo óptimo ronda 3e-3 con loss cercano a 2.93, y se discute cómo transfieren estos hallazgos a escalas mayores. |
| [52:47](https://www.youtube.com/watch?v=JLcCYvUawsM&t=3167s) | **Ejemplo de assignment: ablaciones de arquitectura** | Se muestran ablaciones quitando prenorm, residuals, MLP, attention y positional embeddings, y la importancia relativa de cada componente. |
| [56:28](https://www.youtube.com/watch?v=JLcCYvUawsM&t=3388s) | **Exploración de residual connections** | Se prueban escalados y ruido gaussiano en la residual con dos learning rates, y se debate cómo decidir cuántos runs hacer y cómo se darán feedback y soluciones. |
| [1:02:17](https://www.youtube.com/watch?v=JLcCYvUawsM&t=3737s) | **Quiz de muestra y resultados** | Se toma un quiz de práctica y se revelan respuestas: sin prenorm necesita menor learning rate, sin residuals no entrena, y la residual doble no cambia el loss. |
| [1:07:48](https://www.youtube.com/watch?v=JLcCYvUawsM&t=4068s) | **Preguntas finales sobre RoPE y cierre** | Se explica que sin positional embeddings el modelo igual entrena porque el masking de attention filtra información posicional. |

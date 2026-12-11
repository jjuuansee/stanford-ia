# Societal impact of ML (Guest lecture by Prof. James Zou) · Lecture 18

**CS229 — Machine Learning (Primavera 2022)** · Clase 18 de 19 · 59 min · [Ver en YouTube](https://www.youtube.com/watch?v=UyPn-QR8A7I)

## Resumen

Clase invitada de James Zou (Stanford) sobre el impacto social del ML, con foco en salud. Recorre casos reales como EchoNet para ecocardiogramas, TrueImage para mejorar fotos de telemedicina y Trial Pathfinder para ensayos clínicos. Después analiza por qué un modelo de detección de cáncer de piel cayó de performance en pacientes de Stanford, y propone auditorías, data Shapley, explicaciones de errores y evaluación con humanos en el loop.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** EchoNet y fracción de eyección, CNN espacio-temporal, Segmentación en tiempo real, TrueImage y calidad de imagen, Trial Pathfinder, AUC y sensibilidad, Distribution shift, Etiquetas ruidosas en el test set, Sesgo por tono de piel, Auditoría de dispositivos aprobados por la FDA, Data Shapley, Explicaciones de errores con conceptos, Human-in-the-loop, Gradio

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=UyPn-QR8A7I) | **Introducción al ML aplicado en salud** | El profesor presenta su grupo en Stanford y el plan de la charla: casos de estudio y desafíos al desplegar AI en salud. |
| [00:36](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=36s) | **EchoNet: ecocardiogramas y fracción de eyección** | Se explica el flujo clínico manual sobre ultrasonidos cardíacos y cómo EchoNet automatiza segmentación y cálculo de la fracción de eyección. |
| [03:14](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=194s) | **Arquitectura espacio-temporal y validación en Cedars-Sinai** | Se describe la red convolucional espacio-temporal con dos ramas, la agregación por latido y la validación sin cambios en otro hospital con AUC cercano a 0.96. |
| [08:26](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=506s) | **TrueImage: guía en tiempo real para fotos clínicas** | Se presenta un sistema que corre en el celular del paciente, evalúa la calidad de la foto de piel y da feedback para mejorarla antes de la telemedicina, con estudio prospectivo en Stanford. |
| [19:05](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=1145s) | **Trial Pathfinder: diseño de cohortes para ensayos clínicos** | Se muestra cómo ML ayuda a elegir pacientes elegibles y diversos para ensayos clínicos costosos, con un piloto en Roche Genentech. |
| [20:36](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=1236s) | **Desafíos del despliegue y caso de melanoma** | Se plantea el problema de desplegar ML tras entrenarlo y se introduce el caso de clasificadores de cáncer de piel orientados al consumidor. |
| [25:18](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=1518s) | **Caída de performance de modelos dermatológicos en Stanford** | Tres modelos con AUC alto en sus papers bajan a alrededor de 0.6 al probarse en pacientes reales de Stanford, y la clase discute posibles causas. |
| [30:05](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=1805s) | **Auditoría: etiquetas erróneas, distribution shift y sesgo** | Se identifican como causas principales las etiquetas visuales ruidosas, el cambio en la distribución de enfermedades y el bajo rendimiento en pieles oscuras por falta de datos. |
| [33:46](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=2026s) | **Auditoría de dispositivos médicos aprobados por la FDA** | Se muestra que la mayoría de los más de 100 dispositivos se evaluaron en un solo sitio y con estudios retrospectivos, y se discute la diferencia de exigencia regulatoria respecto de los fármacos. |
| [37:59](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=2279s) | **Recomendaciones: transparencia sobre los datos de evaluación** | Se relevó qué datasets privados y públicos se usan para benchmarkear modelos de dermatología y se muestra el dataset público de videos cardíacos que liberó el grupo. |
| [41:10](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=2470s) | **Data Shapley: atribuir desempeño a cada dato de entrenamiento** | Se explica cómo calcular un score por ejemplo de entrenamiento, usarlo para reponderar el entrenamiento y mejorar el modelo sin recolectar datos nuevos. |
| [45:54](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=2754s) | **Explicaciones en lenguaje natural de los errores del modelo** | Un explicador basado en un banco de conceptos identifica causas de error como piel oscura, desenfoque, zoom o pelo, lo que ayuda a encontrar puntos ciegos y a decidir qué datos recolectar. |
| [50:41](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=3041s) | **Evaluación con humanos en el loop y Gradio** | Se argumenta que hay que optimizar el uso final con personas y no solo accuracy en datasets estáticos, y se presenta Gradio para crear interfaces de feedback con una línea de Python. |
| [54:27](https://www.youtube.com/watch?v=UyPn-QR8A7I&t=3267s) | **Resumen de lecciones y preguntas sobre Shapley y conceptos** | Se recapitulan las cuatro lecciones sobre transparencia, Shapley, explicaciones y humanos en el loop, y se responden preguntas sobre el origen de Shapley en teoría de juegos y el banco de conceptos. |

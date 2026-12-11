# Stanford Seminar - A Billion Medical Devices - Using far from perfect ML to help patients

**Videos sueltos de IA** · Clase 28 de 98 · 59 min · [Ver en YouTube](https://www.youtube.com/watch?v=fkZFCyp-iHs)

## Resumen

Mayank Goel (CMU) presenta su trabajo sobre salud digital con sensado y machine learning imperfectos, usando cámaras, cámaras térmicas y wearables de consumo. Muestra casos de monitoreo de respiración, apnea del sueño, depresión en estudiantes, ADHD y cuidado de heridas, y discute la necesidad de diseñar sistemas explicables que pidan input al usuario sin sobrecargarlo.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Optical flow para estimar movimiento y respiración, Cámara térmica para detectar respiración, Sensado explicable para usuarios no expertos, Apnea del sueño con señales multimodales, Wearables con error elevado en calorías, Depresión predicha con datos de smartphone y Fitbit, EMAs (evaluación momentánea ecológica), Generalización entre poblaciones y cambios de comportamiento, Diagnóstico subjetivo de ADHD y contexto de padres, Asistente contextual con diálogo para cuidado de heridas, LLMs con respuestas médicamente peligrosas, Guardrails y personalización por clínica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fkZFCyp-iHs) | **Introducción y presentación del grupo de investigación** | Se presenta el orador, su lab en CMU y la idea de usar ML imperfecto para ayudar a pacientes con dispositivos de consumo. |
| [01:11](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=71s) | **Salud en casa, COVID y motivación personal** | Se explica la necesidad de monitoreo domiciliario y se cuenta la experiencia de cuidar a la madre con COVID mediante la frecuencia respiratoria. |
| [03:49](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=229s) | **Monitoreo de respiración con cámara y optical flow** | Se muestra un sistema simple que usa optical flow sobre video de una persona durmiendo para estimar la frecuencia respiratoria. |
| [06:00](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=360s) | **Usuario experto y necesidad de explicabilidad** | Se discute que el usuario real no es el investigador, por lo que el sensado debe ser entendible y requerir poca carga. |
| [08:05](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=485s) | **Marco de sensado, compartir y explicar salud** | Se describe el enfoque de medir resultados de salud, comunicarlos a pacientes y familiares y ayudarlos a actuar. |
| [09:08](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=548s) | **Cámara térmica para medir frecuencia respiratoria** | Se explica cómo la imagen térmica capta la evaporación y el aire exhalado en fosas nasales, lo que mejora la robustez frente al movimiento. |
| [10:40](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=640s) | **Error en estimación de calorías de wearables** | Se muestra que los smartwatches tienen alrededor de 40% de error en calorías y que sumar frecuencia respiratoria lo reduce a cerca de 5%. |
| [12:15](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=735s) | **Detección de apnea del sueño con sensado térmico** | Se presenta un estimador de apnea que combina flujo nasal térmico con movimiento de pecho, con datos recolectados en clínicas de India. |
| [16:22](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=982s) | **Sensado indirecto con Wi-Fi frente a sensado directo** | Se comparan los enfoques basados en routers Wi-Fi con los directos, señalando sus límites con varias personas o movimiento. |
| [17:53](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=1073s) | **Detección de depresión en estudiantes universitarios** | Se describe un estudio de 16 semanas con 138 estudiantes usando Fitbit y smartwatch, con encuestas al inicio y al final. |
| [21:01](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=1261s) | **Predicción temporal, cambios de conducta y generalización** | Se analiza cómo mejora la predicción con más semanas de datos, cae por cambios abruptos como exámenes o pandemia y no generaliza entre poblaciones. |
| [24:07](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=1447s) | **Esclerosis múltiple, EMAs y datos más finos** | Se extiende el enfoque a pacientes con esclerosis múltiple, sumando preguntas periódicas de ánimo y fatiga, con resultados de 50 a 70% que mejoran con anclaje en el periodo de cuarentena. |
| [29:21](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=1761s) | **Datos longitudinales y limitaciones de la predicción** | Se discute que la predicción funciona mejor en estudiantes o pacientes con trayectorias claras, y que en población general el problema es mucho más difícil. |
| [30:24](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=1824s) | **ADHD en niños y diagnóstico subjetivo** | Se muestra que el diagnóstico varía por fecha de nacimiento y se propone usar sensado de actividad con etiquetas de los padres como apoyo a la decisión clínica. |
| [33:30](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2010s) | **Reconocimiento de pose con smartwatch y teléfono** | Se presenta un modelo que identifica la postura del usuario usando sensores de teléfono y reloj, originalmente pensado para VR. |
| [34:33](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2073s) | **Notificaciones en el momento adecuado para el usuario** | Se discute cómo pedir input en momentos de incertidumbre y cómo un psiquiatra sugirió enfocar las notificaciones en lo positivo. |
| [36:39](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2199s) | **Asistente para cuidado de heridas y forecasting** | Se presenta un asistente contextual para pacientes con cirugía de cáncer de piel, que reconoce pasos del procedimiento y predice cuándo deben hacerse. |
| [41:19](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2479s) | **Demo de asistente de café con diálogo en tiempo real** | Se muestra un sistema que usa solo smartwatch y diálogo con el usuario para guiar la preparación de café y mejorar la precisión. |
| [44:25](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2665s) | **LLMs con respuestas médicas erróneas y peligrosas** | Se reporta un estudio donde la mitad de las respuestas de LLMs fueron incorrectas y entre 8 y 10% médicamente dañinas. |
| [45:27](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2727s) | **Demencia, autonomía y privacidad del paciente** | Se plantea que los pacientes con demencia necesitan otros apoyos y que el sistema debe preservar su autonomía y privacidad. |
| [46:28](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2788s) | **Preguntas: modelos unificados frente a sensores específicos** | Se discute si conviene un modelo multimodal unificado o modelos pequeños y específicos para cada sensor y problema, con riesgo de la cola larga. |
| [49:04](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=2944s) | **LLMs, fine-tuning y guardrails en clínica** | Se explica que los modelos mejoran pero siguen errando, y se propone educar a médicos y usar creencias clínicas para restringir respuestas. |
| [51:42](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=3102s) | **Estrés versus depresión y etiquetas imperfectas** | Se admite que los sensores no distinguen bien estrés de depresión y que las etiquetas clínicas pueden ser ruidosas, por lo que se mejoró el ground truth con psiquiatras. |
| [54:47](https://www.youtube.com/watch?v=fkZFCyp-iHs&t=3287s) | **Intervenciones, quantified self y personalización** | Se debaten los límites del quantified self, la personalización por cultura e individuo, y la idea de intervenir sobre familiares, cerrando la charla y las preguntas. |

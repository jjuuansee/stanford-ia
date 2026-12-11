# General Intro

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 1 de 60 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZiwogMtbjr4)

## Resumen

Es la primera clase de CS221 (Stanford, otoño 2021), en la que Dorsa Sadigh y Percy Liang presentan la logística del curso: módulos pregrabados, faculty chats, exámenes, homeworks y honor code. Después introducen el paradigma de modelado, inferencia y aprendizaje, recorren los tipos de modelos (reflex, estados, variables y lógica) y cierran con un repaso histórico de la IA simbólica y la neural.

**Temas:** [Logística del curso](../../temas/logistica-del-curso.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Modelado, inferencia y aprendizaje (tres pilares), Modelos reflex (clasificadores lineales, redes profundas), Modelos basados en estados (search, MDPs, juegos adversariales), Problemas de satisfacción de restricciones (CSP), Bayesian networks, Lógica y base de conocimiento del asistente virtual, Generalización en machine learning, Perceptrón y backpropagation, Test de Turing, Sistemas expertos y los inviernos de la IA, Honor code y detección de copias con MOSS, Evaluación: homeworks 55%, exámenes 40%, participación 5%

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZiwogMtbjr4) | **Presentación de los docentes y plan de la clase** | Dorsa Sadigh y Percy Liang se presentan, comentan sus líneas de investigación y describen el temario de la sesión. |
| [02:09](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=129s) | **Formato del curso: módulos, sesiones y office hours** | Se explican los módulos pregrabados, los faculty chats y problem sessions de los lunes y miércoles, los homework parties y las office hours presenciales y virtuales. |
| [10:02](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=602s) | **Prerrequisitos de programación y matemática** | Se piden conocimientos de Python, discrete math, probabilidad y álgebra lineal, y se recomienda revisar los módulos de repaso y la primera tarea. |
| [12:39](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=759s) | **Evaluación: homeworks, exámenes y participación** | Se detallan los ocho homeworks con autograding y componente ética, los dos exámenes de 100 minutos en modalidad open book, y los puntos de participación. |
| [16:54](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=1014s) | **Faculty chats y proyecto opcional** | Se explica la participación obligatoria en un faculty chat y el formato del proyecto opcional en grupos de hasta cuatro personas, con hitos y check-in con el CA. |
| [21:38](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=1298s) | **Honor code, comunicación en Ed y preguntas** | Se aclara qué colaboración está permitida (ideas sí, código y write-ups no), se advierte sobre MOSS y se indica cómo usar Ed y el correo de contacto. |
| [27:17](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=1637s) | **Los tres pilares: modelado, inferencia y aprendizaje** | Se presenta el paradigma que guía el curso: modelar un problema real con un formalismo, inferir respuestas sobre el modelo y usar datos para completar sus parámetros. |
| [31:56](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=1916s) | **Plan del curso y fundamentos de machine learning** | Se describe la progresión de modelos de baja a alta inteligencia y se introduce machine learning como pasar complejidad del código a los datos, con el problema de generalización. |
| [33:58](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=2038s) | **Modelos reflex: intuición y ejemplos** | Se ilustra con el ejemplo del zebra que los modelos reflex son feedforward, como los clasificadores lineales y las redes profundas, con inferencia muy simple. |
| [35:31](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=2131s) | **Modelos basados en estados: búsqueda, MDPs y juegos** | Se introducen los problemas de búsqueda, los Markov decision processes con incertidumbre y los juegos adversariales, con ejemplos como ajedrez y Pac-Man. |
| [38:42](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=2322s) | **Modelos basados en variables: CSP y Bayesian networks** | Se contrasta Sudoku y la planificación con restricciones duras frente al seguimiento de un auto con Bayesian networks y dependencias blandas. |
| [41:48](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=2508s) | **Lógica y demo del asistente virtual** | Se muestra una demo en la que el asistente recibe hechos y reglas, detecta contradicciones y razona sobre ellos, a diferencia de entrenar una red con millones de imágenes. |
| [46:31](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=2791s) | **Recap del curso y icebreaker en grupos** | Se resume el recorrido por modelos y el paradigma de modelar, inferir y aprender, y luego los estudiantes discuten en breakout rooms los beneficios y riesgos de la IA. |
| [49:08](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=2948s) | **Turing, Dartmouth y las tres corrientes de la IA** | Se presenta el paper de Turing de 1950 y su test, la separación entre el qué y el cómo, y se anticipan las corrientes simbólica, neural y estadística. |
| [52:16](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=3136s) | **IA simbólica: optimismo, sistemas expertos e invierno** | Se repasan los primeros logros y el optimismo de los años 50, el fracaso de la traducción automática, los sistemas expertos de los 70-80 y las limitaciones que llevaron al segundo invierno. |
| [1:00:40](https://www.youtube.com/watch?v=ZiwogMtbjr4&t=3640s) | **Historia de la IA neural y cierre de la clase** | Se repasan las neuronas de McCulloch y Pitts, el perceptrón, la crítica de Minsky y Papert, backpropagation, AlexNet y AlphaGo, y se cierra conectando simbólico con neural. |

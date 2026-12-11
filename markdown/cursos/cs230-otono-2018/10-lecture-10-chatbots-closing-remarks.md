# Lecture 10 - Chatbots / Closing Remarks

**CS230 — Deep Learning (Otoño 2018)** · Clase 10 de 10 · 54 min · [Ver en YouTube](https://www.youtube.com/watch?v=IFLstgCNOA4)

## Resumen

Última clase de CS230 (Stanford, otoño 2018), donde se construye paso a paso un chatbot para inscribir alumnos y consultar cursos, usando intent detection, slot filling con etiquetas BIO, entrenamiento conjunto y redes de memoria para manejar contexto. Después se repasan la evaluación de chatbots, los asistentes por voz, consejos para el proyecto final, próximos pasos y un cierre de Andrew Ng sobre el impacto de la IA fuera de la industria del software.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Intent detection, Slot filling, Etiquetado BIO, Entrenamiento conjunto (joint training), Data augmentation con plantillas, End-to-end memory networks, Manejo de contexto multi-turn, Knowledge graph, Evaluación con precision, recall y F1, Mean Opinion Score, Speech-to-text y text-to-speech, Aprendizaje por refuerzo para elegir respuestas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IFLstgCNOA4) | **Bienvenida, repaso del curso y concurso de Menti** | Se repasan los temas vistos en diez semanas y se anuncia un concurso con créditos de GPU como premio. |
| [02:11](https://www.youtube.com/watch?v=IFLstgCNOA4&t=131s) | **Caso de estudio: chatbot para inscribirse en cursos** | Se presentan dos objetivos del asistente, inscribir alumnos y consultar oferta de materias, acotados a un dominio restringido. |
| [03:50](https://www.youtube.com/watch?v=IFLstgCNOA4&t=230s) | **Lluvia de ideas de métodos para el chatbot** | Los alumnos proponen RNN, transfer learning, attention, RL y embeddings, y el docente comenta cuáles tienen sentido. |
| [06:37](https://www.youtube.com/watch?v=IFLstgCNOA4&t=397s) | **Vocabulario: utterance, intent, slots y turns** | Se definen los términos básicos de los asistentes conversacionales y la diferencia entre diálogos de un turno y de varios turnos. |
| [09:13](https://www.youtube.com/watch?v=IFLstgCNOA4&t=553s) | **Detección de intención: datos y arquitectura** | Se analiza qué datos hacen falta (pares de frases e intención) y si conviene usar RNN o CNN para clasificar la intención. |
| [12:20](https://www.youtube.com/watch?v=IFLstgCNOA4&t=740s) | **Slot filling y etiquetado BIO** | Se explica cómo etiquetar cada palabra con B, I y O para detectar slots de varias palabras, usando el ejemplo de vuelos. |
| [15:29](https://www.youtube.com/watch?v=IFLstgCNOA4&t=929s) | **Entrenamiento conjunto de intención y slots** | Se propone compartir las capas iniciales y sumar dos funciones de pérdida, una para la intención y otra para los slots. |
| [18:11](https://www.youtube.com/watch?v=IFLstgCNOA4&t=1091s) | **Cómo conseguir datos etiquetados** | Se discuten opciones como Mechanical Turk, etiquetado manual, uso de datasets existentes y taggers ya entrenados. |
| [21:54](https://www.youtube.com/watch?v=IFLstgCNOA4&t=1314s) | **Data augmentation con plantillas y bases de datos** | Se generan frases nuevas insertando ciudades, fechas, cursos y códigos en plantillas, con etiquetas automáticas. |
| [24:00](https://www.youtube.com/watch?v=IFLstgCNOA4&t=1440s) | **Ejemplos de inscripción completa y con slots faltantes** | Se muestra cómo el sistema detecta la intención, identifica slots y decide cuándo pedir más información al usuario. |
| [26:06](https://www.youtube.com/watch?v=IFLstgCNOA4&t=1566s) | **Manejo de contexto con memory networks** | Se describe una arquitectura que guarda el historial de mensajes y usa atención para resolver slots como el cuatrimestre o el año. |
| [29:47](https://www.youtube.com/watch?v=IFLstgCNOA4&t=1787s) | **Recap del flujo de diálogo con slots faltantes** | Se repasa paso a paso cómo el bot pide el cuatrimestre, recibe la respuesta, completa los slots y realiza la inscripción. |
| [30:50](https://www.youtube.com/watch?v=IFLstgCNOA4&t=1850s) | **Escalar el chatbot con knowledge graphs** | Se plantea que sin límites de intenciones y slots conviene usar un grafo de conocimiento que guíe qué preguntar después. |
| [32:59](https://www.youtube.com/watch?v=IFLstgCNOA4&t=1979s) | **Evaluación del chatbot: métricas y juicio humano** | Se mencionan precision, recall y F1 por módulo, y evaluaciones humanas con escalas de puntaje como en un paper de RL de 2017. |
| [36:48](https://www.youtube.com/watch?v=IFLstgCNOA4&t=2208s) | **Asistentes por voz: speech-to-text y text-to-speech** | Se indica qué módulos hacen falta para pasar de texto a voz y se citan papers como Deep Speech 2, Tacotron 2 y WaveNet. |
| [37:22](https://www.youtube.com/watch?v=IFLstgCNOA4&t=2242s) | **Consejos y rúbrica para el proyecto final** | Se detallan los criterios de evaluación: abstract, tuning de hiperparámetros, redacción, justificación de decisiones, código y límite de cinco páginas. |
| [41:03](https://www.youtube.com/watch?v=IFLstgCNOA4&t=2463s) | **Próximos pasos después de CS230** | Se recomiendan materias de Stanford como NLP, visión, modelos generativos, grafos probabilísticos, CS229 y reinforcement learning. |
| [42:42](https://www.youtube.com/watch?v=IFLstgCNOA4&t=2562s) | **Historia de las GPUs y el impacto de los estudiantes** | Andrew Ng cuenta el origen del primer servidor con GPU construido en un dormitorio y destaca que el trabajo de los alumnos puede importar. |
| [45:23](https://www.youtube.com/watch?v=IFLstgCNOA4&t=2723s) | **Ejemplos de aplicación: tostado de café y radiografías** | Se mencionan la optimización del tostado de café con machine learning y una app que diagnostica radiografías para zonas con poco acceso a radiólogos. |
| [48:02](https://www.youtube.com/watch?v=IFLstgCNOA4&t=2882s) | **Oportunidades de impacto social de la IA** | Se plantea que las habilidades en deep learning son escasas y pueden aplicarse a salud, clima, educación y manufactura. |
| [50:09](https://www.youtube.com/watch?v=IFLstgCNOA4&t=3009s) | **Anécdota del tractor y disfrutar del trabajo** | Ng cuenta su experiencia manejando un tractor como metáfora de que el trabajo con IA también debe ser divertido. |
| [51:46](https://www.youtube.com/watch?v=IFLstgCNOA4&t=3106s) | **Oportunidades de IA fuera de la industria del software** | Se argumenta que la mayor parte de la actividad económica y las oportunidades para la IA están fuera del sector software. |
| [52:51](https://www.youtube.com/watch?v=IFLstgCNOA4&t=3171s) | **Agradecimientos y cierre del curso** | El equipo docente agradece el trabajo de los alumnos, invita a ver los proyectos en la sesión de posters y despide la clase. |

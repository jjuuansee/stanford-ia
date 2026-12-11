# Stanford Seminar - Human in the Loop Reinforcement Learning

**Videos sueltos de IA** · Clase 85 de 98 · 55 min · [Ver en YouTube](https://www.youtube.com/watch?v=nj5t1Q_ANlw)

## Resumen

La charla de Emma Brunskill (Stanford) plantea cómo aplicar aprendizaje por refuerzo cuando hay personas en el bucle, como estudiantes o pacientes, donde los modelos son difíciles y los errores tienen alto costo. Se analizan la evaluación de políticas con datos históricos, el sesgo de los estimadores y la posibilidad de ampliar el sistema con nuevas acciones y features aportadas por expertos o multitudes.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** aprendizaje por refuerzo, policy, función de recompensa, humano en el bucle, evaluación off-policy, importance sampling, inferencia contrafactual, batch policy selection, mala especificación del modelo, sesgo y varianza de estimadores, ampliación del espacio de acciones, aprendizaje por demostración, no estacionariedad, tutor de histogramas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nj5t1Q_ANlw) | **La IA como amplificador, no como reemplazo** | Se abre con la escena de Matrix sobre educación instantánea y se contrapone la visión de la IA como amplificador de capacidades humanas frente a la de reemplazo. |
| [02:18](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=138s) | **Aprendizaje por refuerzo con humano en el bucle** | Se presenta el esquema agente-acción-observación-recompensa aplicado a educación, y la definición de policy y de función objetivo. |
| [04:22](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=262s) | **Aplicaciones en salud, marketing, Atari, Go y robótica** | Se repasan ejemplos de dosificación de medicamentos, marketing y los avances en videojuegos, Go y robótica con aprendizaje por refuerzo. |
| [06:27](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=387s) | **Por qué las personas no son como videojuegos o robots** | Se contrasta probar a bajo costo en simulaciones con el alto riesgo de equivocarse con personas, cuyos modelos son poco confiables. |
| [08:02](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=482s) | **Razonamiento contrafactual con datos de aulas** | Mediante el ejemplo de dos grupos de clase con órdenes de actividades distintos, se muestra que no podemos observar el resultado de la alternativa no tomada. |
| [10:37](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=637s) | **Generalización y selección de políticas con datos históricos** | Se discuten ejemplos de mantenimiento y salud, el problema combinatorio de las decisiones y el enfoque de batch policy selection, con referencia a Judea Pearl. |
| [13:16](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=796s) | **Caso Refraction: juego educativo de fracciones** | Se introduce el juego Refraction, con cerca de 500.000 estudiantes, y el objetivo de ordenar niveles para maximizar el compromiso. |
| [14:51](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=891s) | **Modelar al jugador y usarlo como simulador** | Se propone construir un modelo predictivo del estudiante con unos 11.000 datos y optimizar la política dentro de ese simulador. |
| [16:23](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=983s) | **Modelos más precisos que producen peores políticas** | Un gráfico muestra que mejorar la log-likelihood del modelo empeora el desempeño de la política óptima resultante. |
| [18:29](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=1109s) | **Desajuste entre precisión predictiva y decisiones** | Con el ejemplo de un robot que hace té se explica que un modelo predictivo modela variables irrelevantes para la decisión. |
| [20:34](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=1234s) | **Evaluación directa de políticas con importance sampling** | Se propone estimar directamente el desempeño de una política sin modelar al jugador, lo que logró 30% más de engagement. |
| [23:11](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=1391s) | **Varianza y sesgo de selección en estimadores** | Se explica que el importance sampling puede tener alta varianza que crece con las decisiones, y que estimadores insesgados pueden favorecer sistemáticamente la peor opción. |
| [24:46](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=1486s) | **Tutor de histogramas y recompensa mal definida** | El sistema dejó de enseñar seis de ocho habilidades porque la métrica de post-test dividida por la raíz del número de problemas lo llevó a omitirlas. |
| [28:25](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=1705s) | **Autodiagnóstico y necesidad de inventar acciones** | El sistema detecta que su rendimiento se estanca en 70%, y se argumenta que hace falta inventar nuevas acciones, como lo hacen las personas. |
| [30:27](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=1827s) | **Ampliar acciones con expertos o multitudes de forma dirigida** | Se propone pedir nuevas acciones solo donde hay evidencia de bajo desempeño, con simulaciones que muestran que esto supera a agregar acciones al azar. |
| [34:35](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=2075s) | **Pistas en problemas de palabras y features por utilidad** | Se aplica la ampliación de acciones a pistas de problemas matemáticos y se presenta una forma de agregar features del estudiante según su utilidad, con ejemplo de grid world. |
| [37:44](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=2264s) | **Crowd work y ejemplos resueltos para entrenar trabajadores** | Se muestra cómo usar soluciones generadas por trabajadores de crowd como ejemplos resueltos para entrenar a otros, con un ciclo de creación, validación y entrenamiento. |
| [39:48](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=2388s) | **Enseñar no es hacer: entrenar a los entrenadores** | Se discute que aprender por demostración no alcanza, y que los estudiantes de educación que daban pistas no mejoraron el sistema porque no tenían entrenamiento ni feedback oportuno. |
| [42:55](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=2575s) | **Preguntas sobre aprendizaje de funciones de recompensa** | Se discute aprender la recompensa a partir de preferencias o inverse reinforcement learning, y cómo un buen coach expande los objetivos de la persona. |
| [45:28](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=2728s) | **Equidad, objetivos sociales y recompensas de largo plazo** | Se debate entre maximizar el promedio o garantizar un mínimo para cada estudiante, y cómo medir resultados de largo plazo como carrera o college. |
| [49:09](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=2949s) | **Estudiantes adversarios, sesgos y no estacionariedad** | Se plantea que los humanos pueden ser cooperativos o adversarios, que los modelos pueden heredar sesgos correlacionados, y que las preferencias cambian con el tiempo. |
| [52:14](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=3134s) | **Futuro de la educación y tutores de por vida** | Se sostiene que las universidades seguirán por lo social, y se imagina un coach personalizado para el aprendizaje continuo, con ejemplos como Question Reader. |
| [54:18](https://www.youtube.com/watch?v=nj5t1Q_ANlw&t=3258s) | **Diseñar para el fallo y optimizar el éxito estudiantil** | Se responde sobre cuándo el sistema debe pedir ayuda y se propone optimizar metacognición e intervenciones de mindset en vez de solo qué actividad dar. |

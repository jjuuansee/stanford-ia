# Stanford Seminar - Accounting for Human Engagement Behavior to Enhance AI-Assisted Decision Making

**Videos sueltos de IA** · Clase 34 de 98 · 51 min · [Ver en YouTube](https://www.youtube.com/watch?v=SckGKtuG5Ek)

## Resumen

Charla de Stanford sobre cómo mejorar la toma de decisiones asistida por IA, a partir de estudios empíricos sobre cómo las personas confían en las recomendaciones de los modelos. Luego presenta intervenciones de diseño que estiman cuándo acierta cada parte, modelos de IA que consideran el comportamiento humano al entrenarse y el uso de un LLM como abogado del diablo en decisiones grupales.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** Complementariedad humano-IA, Confianza y confiabilidad (reliance), Confianza propia (decision confidence), Sesgo de confirmación, Acuerdo entre humano e IA como heurística, Estimación de probabilidad de acierto humano, Árboles de decisión para modelar al decisor, Workflow adaptativo de presentación de la IA, Entrenamiento consciente del comportamiento humano, Sobreconfianza en la IA en grupos, Abogado del diablo con LLM, Ataques adversarios a la confianza humana

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SckGKtuG5Ek) | **Introducción a la toma de decisiones asistida por IA** | Se plantea que la IA transformó la decisión humana en una tarea conjunta y que la complementariedad esperada rara vez se observa. |
| [02:46](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=166s) | **Lecciones empíricas sobre confianza en la IA** | Se resume que la confianza depende del desempeño observado de la IA y de la confianza propia, y que sin desempeño visible se usa el acuerdo con el juicio humano como señal. |
| [04:52](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=292s) | **Experimento de speed dating y estudio piloto** | Se describe la tarea de predecir si una cita volvería a verse, y un piloto que clasifica las instancias según el acierto y la confianza humana. |
| [07:27](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=447s) | **Diseño experimental en dos fases** | Se explican las cuatro categorías de instancias y los tres tratamientos con distinto nivel de acuerdo entre IA y humanos, manteniendo constante la precisión de la IA. |
| [11:36](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=696s) | **Fase dos y medición de confianza en la IA** | En la segunda fase la IA da las mismas recomendaciones en los tres tratamientos y se miden la percepción de la IA y la frecuencia de seguimiento. |
| [13:09](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=789s) | **Resultados: el acuerdo sesga la confianza** | Mayor acuerdo previo aumenta la percepción positiva y el seguimiento de la IA, aun cuando sus recomendaciones son idénticas, lo que sugiere sesgo de confirmación. |
| [15:47](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=947s) | **Riesgos del sesgo de confirmación y vulnerabilidades** | Se muestra que el exceso o defecto de confianza depende del acuerdo y no de la corrección, y que un adversario podría explotar esto atacando la IA en casos de alta confianza humana. |
| [17:53](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1073s) | **Del entendimiento al diseño de intervenciones** | Se plantea la necesidad de que las personas sepan dónde son fuertes o débiles frente a la IA para aprovechar la complementariedad. |
| [19:27](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1167s) | **Desafíos para estimar y comunicar la corrección** | Se identifican dos retos: estimar la probabilidad de acierto humano sin ground truth y comunicar esa información de forma que guíe la decisión. |
| [20:59](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1259s) | **Estimación de la probabilidad de acierto humano** | Se propone aprender un árbol de decisión con las decisiones del usuario, validar sus reglas y estimar el acierto con casos similares del conjunto de entrenamiento. |
| [24:06](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1446s) | **Primera intervención: mostrar probabilidades directamente** | Se presenta una interfaz que muestra de forma explícita la probabilidad estimada de acierto de la persona y de la IA, junto con su confianza calibrada. |
| [25:09](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1509s) | **Intervenciones adaptativas de presentación y recomendación** | Se describen dos formas de adaptar la presentación: mostrar primero la recomendación de la IA o solo la explicación, según quién tenga más probabilidad de acertar. |
| [28:49](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1729s) | **Resultados experimentales de las intervenciones** | Las intervenciones mejoran levemente la precisión, sobre todo al reducir la dependencia excesiva en los casos donde la IA se equivoca. |
| [30:22](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1822s) | **Reentrenar la IA según el comportamiento humano** | Se propone una función de pérdida ponderada que pondera cada instancia según la confianza humana, optimizando el desempeño conjunto del equipo. |
| [32:59](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=1979s) | **Decisiones grupales asistidas por IA** | Se compara el comportamiento de individuos y grupos ante la IA en un caso de reincidencia, y se observa que los grupos dependen aún más de la recomendación. |
| [37:40](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=2260s) | **Abogado del diablo con modelos de lenguaje** | Se explica por qué un LLM podría reemplazar al abogado del diablo humano y se comparan variantes: contra la mayoría o contra la IA, y estática o dinámica. |
| [41:18](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=2478s) | **Resultados y comportamientos emergentes del LLM** | El LLM dinámico que argumenta contra la IA mejora la precisión grupal y reduce la sobredependencia, además de incentivar la participación y revisar supuestos. |
| [44:27](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=2667s) | **Preguntas sobre la calidad de la IA adversaria** | Se discute si el beneficio depende de la calidad de la IA y se reconoce que, con un modelo muy bueno, el abogado del diablo podría perjudicar. |
| [47:09](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=2829s) | **Preguntas sobre ground truth y el dataset** | Se aclara que el dataset de reincidencia provee la verdad de base para evaluar las decisiones, lo que en la práctica se reemplazaría por verificación futura. |
| [48:44](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=2924s) | **Preguntas sobre el rol de facilitador del LLM** | Se explica que el prompt pedía un método socrático y que el modelo mostró rol de facilitador sin que se programara, lo que queda como trabajo futuro. |
| [50:16](https://www.youtube.com/watch?v=SckGKtuG5Ek&t=3016s) | **Cierre y conclusiones de la charla** | Se resume que entender el engagement humano permite diseñar IA adaptativa y reentrenar modelos para ajustarse al comportamiento de las personas. |

# Strategic Games

**CS25 — Transformers United** · Clase 14 de 50 · 53 min · [Ver en YouTube](https://www.youtube.com/watch?v=phWxl0nkgKk)

## Resumen

Noam Brown (CS25, Stanford) explica por qué el search en tiempo de inferencia es tan valioso en juegos estratégicos: en poker y Go equivale a escalar el modelo cientos de miles de veces. Después presenta Cicero, un agente que juega Diplomacy combinando planning y diálogo en lenguaje natural, y responde preguntas de la clase.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** search en tiempo de inferencia, test-time compute, Monte Carlo tree search, equilibrio de Nash y exploitability, depth-limited search, self-play, Diplomacy, piKL (regularización KL hacia humanos), anchor policies, modelo de diálogo condicionado en intenciones, filtros de mensajes por valor esperado, Bitter Lesson

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=phWxl0nkgKk) | **Search frente a cómputo en poker** | Explica que los bots de poker que actúan al instante tienen menos rendimiento que los humanos que piensan, y muestra que el search equivale a escalar el modelo unas 100.000 veces. |
| [04:21](https://www.youtube.com/watch?v=phWxl0nkgKk&t=261s) | **Victorias de poker y depth-limited search** | Repasa las competencias Brains vs AI de 2017 y Pluribus en 2019, y cómo depth-limited search permitió entrenar barato con pocas CPUs. |
| [04:52](https://www.youtube.com/watch?v=phWxl0nkgKk&t=292s) | **Search en Go y AlphaGo Zero** | Muestra que ningún bot de Go sin search alcanza nivel superhumano y que escalar solo la red haría falta unas 100.000 veces más cómputo. |
| [07:57](https://www.youtube.com/watch?v=phWxl0nkgKk&t=477s) | **Search como escalado de cómputo en inferencia** | Generaliza search a cualquier forma de aumentar el cómputo al responder, y lo conecta con el costo de preentrenar LLMs y con la Bitter Lesson de Sutton. |
| [11:40](https://www.youtube.com/watch?v=phWxl0nkgKk&t=700s) | **Preguntas sobre search y chain of thought** | Responde que chain of thought también es una forma de search y pregunta qué espacio se busca en cada dominio. |
| [12:43](https://www.youtube.com/watch?v=phWxl0nkgKk&t=763s) | **Presentación de Cicero y el juego Diplomacy** | Presenta el equipo y la motivación de elegir Diplomacy, un juego de negociación en lenguaje natural con alianzas y traiciones. |
| [17:31](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1051s) | **Ejemplo de diálogo y mecánica de soporte** | Muestra una conversación real entre Austria (Cicero) y Rusia y explica cómo el soporte entre unidades decide las batallas. |
| [20:07](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1207s) | **Por qué Diplomacy: confianza, multi-agente y NLP** | Argumenta que el juego trata de construir confianza, y que self-play en juegos de suma cero no alcanza cuando hay cooperación y lenguaje. |
| [22:47](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1367s) | **Resultados de Cicero en la liga online** | Informa que Cicero jugó 40 partidas sin ser detectado como bot, quedó en el top 10% y tuvo más del doble del puntaje promedio humano. |
| [24:52](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1492s) | **Arquitectura de Cicero: anchor policies y planning** | Describe el pipeline: el modelo de acción predice las jugadas de todos, el planning mejora esas predicciones y genera intenciones para el diálogo. |
| [26:59](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1619s) | **Modelo de diálogo condicionado en intenciones** | Explica que el modelo de diálogo recibe las intenciones de acción como texto, lo que mejora la coherencia y reduce el ruido en los mensajes. |
| [30:43](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1843s) | **piKL: planning regularizado hacia humanos** | Presenta piKL como un punto medio entre self-play puro e imitación supervisada, controlado por el parámetro lambda en la penalización KL. |
| [36:32](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2192s) | **Filtros de mensajes por valor esperado** | Describe cómo se descartan mensajes que revelan planes de ataque o que no tienen valor estratégico, estimando la respuesta esperada de los demás. |
| [39:09](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2349s) | **Ejemplo de negociación y limitaciones de Cicero** | Muestra una negociación entre Francia y Turquía por Túnez y discute las limitaciones: intenciones de una sola jugada, falta de world model y value model sin diálogo. |
| [42:57](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2577s) | **Generalidad del planning y juegos como benchmark** | Sostiene que el objetivo es un planning general y no juegos específicos, y que los juegos deberían servir como test set y no como training set. |
| [45:01](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2701s) | **Preguntas sobre engaño, negociación real y futuro** | Responde preguntas de la clase sobre si la IA superará a humanos en negociaciones reales, la posibilidad de engaño y el uso de MCTS frente a piKL. |
| [48:20](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2900s) | **Preguntas sobre texto como interfaz y modularidad** | Discute si el intercambio solo en texto limita la comunicación y si conviene un modelo fundacional único o módulos separados por juego. |
| [50:25](https://www.youtube.com/watch?v=phWxl0nkgKk&t=3025s) | **Preguntas sobre fine-tuning y métodos de planning** | Comenta el fine-tuning de LLMs para tareas específicas y qué algoritmos de planning generales podrían escalar mejor que MCTS. |
| [52:35](https://www.youtube.com/watch?v=phWxl0nkgKk&t=3155s) | **Cierre y despedida de la charla** | Cierra con un resumen de Cicero, aclara que la arquitectura es encoder-decoder y ofrece contacto por email para preguntas. |

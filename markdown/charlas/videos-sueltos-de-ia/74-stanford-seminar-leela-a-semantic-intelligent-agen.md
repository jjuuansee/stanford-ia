# Stanford Seminar - Leela: a Semantic Intelligent Agent

**Videos sueltos de IA** · Clase 74 de 98 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=9cjkDatLgVU)

## Resumen

David Michael Wallace presenta Leela, un agente de propósito general con representación semántica funcional, inspirado en el constructivismo de Piaget. Leela aprende en simulación construyendo schemas a partir de la experimentación, sin conocimiento previo codificado a mano. La charla también repasa las limitaciones de las redes neuronales actuales, el progreso del proyecto y su relación con el sentido común y la interpretabilidad.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Leela (agente semántico), Representación semántica funcional, Composabilidad de estados y planes, Constructivismo de Piaget, Schemas y accommodation, Object permanence, Estados sintéticos, Aprendizaje por experimentación, Blocks world, Sentido común, Overfitting frente a generalización, Debugging y explicabilidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9cjkDatLgVU) | **Presentación del equipo y de la agenda** | Wallace presenta al equipo, su origen en el AI Lab del MIT y la agenda de la charla: qué es Leela, por qué se construyó y cómo funciona. |
| [02:45](https://www.youtube.com/watch?v=9cjkDatLgVU&t=165s) | **Representación semántica y composabilidad** | Explica que Leela representa el mundo mediante estados y planes composables, donde el significado de un objeto depende del contexto y de lo que se espera que pase al actuar. |
| [04:51](https://www.youtube.com/watch?v=9cjkDatLgVU&t=291s) | **Inspiración en Piaget y desarrollo infantil** | Describe cómo el diseño de Leela sigue las etapas del desarrollo infantil de Piaget, partiendo de cero y aprendiendo por exploración, con heurísticas innatas como repetir acciones. |
| [08:02](https://www.youtube.com/watch?v=9cjkDatLgVU&t=482s) | **Agente general frente a sistemas especializados** | Compara a Leela con AlphaGo y con agentes de Mario, y muestra que el mismo código sirve para resolver distintos problemas sin software adicional. |
| [11:47](https://www.youtube.com/watch?v=9cjkDatLgVU&t=707s) | **Motivación: fragilidad de los sistemas actuales** | Usa ejemplos de autos autónomos, Siri, el caso de Vicarious con Pac-Man y el reconocimiento de imágenes para mostrar que las redes actuales carecen de modelos de sentido común. |
| [15:56](https://www.youtube.com/watch?v=9cjkDatLgVU&t=956s) | **Automatización, sistemas expertos y redes neuronales** | Revisa la historia de la automatización, los sistemas expertos, Cyc y el deep learning, y argumenta que todos siguen dependiendo de programas escritos a mano. |
| [21:42](https://www.youtube.com/watch?v=9cjkDatLgVU&t=1302s) | **Objetos emergentes, abstracción y schemas** | Argumenta que conceptos como silla o mesa emergen de agrupaciones de schemas y no de definiciones fijas, y que la abstracción evita enumerar todos los casos posibles. |
| [25:21](https://www.youtube.com/watch?v=9cjkDatLgVU&t=1521s) | **Percepción, estado oculto y visión simple** | Describe cómo Leela construye estados a partir de píxeles y propiocepción, sin semántica previa, y cómo podría incorporar visión estereoscópica en el futuro. |
| [34:20](https://www.youtube.com/watch?v=9cjkDatLgVU&t=2060s) | **Experimentos en blocks world frente a OpenAI** | Compara la exploración de Leela en un mundo de bloques con un solver de OpenAI que debe recorrer todo el tablero, y muestra la ventaja de la composición. |
| [35:22](https://www.youtube.com/watch?v=9cjkDatLgVU&t=2122s) | **Adquisición de lenguaje y negación** | Explica que un maestro narra acciones simples para que Leela correlacione palabras con actividad, y discute si necesita estados negativos para representar la negación. |
| [42:03](https://www.youtube.com/watch?v=9cjkDatLgVU&t=2523s) | **Estado actual del desarrollo y demos de manipulación** | Ubica a Leela en el nivel de un bebé de 14 meses, con object permanence y exploración de agarre, y muestra demos de comandos verbales en un mundo simulado. |
| [52:08](https://www.youtube.com/watch?v=9cjkDatLgVU&t=3128s) | **Bootstrapping, constructivismo y repetición de acciones** | Aclara que el mecanismo constructivista está programado en Leela, y explica por qué repetir acciones sirve para construir schemas estadísticamente válidos, como en los experimentos de niños. |
| [59:29](https://www.youtube.com/watch?v=9cjkDatLgVU&t=3569s) | **Determinismo, ruido y sentido común** | Compara el determinismo de Leela con el ruido del sistema nervioso humano, y defiende que lo importante es producir un comportamiento comprensible, es decir, sentido común. |
| [1:02:09](https://www.youtube.com/watch?v=9cjkDatLgVU&t=3729s) | **Debugging, explicaciones y backtracking** | Muestra cómo Leela puede explicar sus planes y reconstruir por qué falló uno, con un ejemplo de bloque que obstruye la trayectoria de la mano. |
| [1:07:33](https://www.youtube.com/watch?v=9cjkDatLgVU&t=4053s) | **Implementación, aprendizaje continuo y supervisión** | Describe las implementaciones en Java y C++, las herramientas de visualización, las limitaciones de memoria y cómo se supervisa a un agente que aprende de forma continua. |
| [1:13:23](https://www.youtube.com/watch?v=9cjkDatLgVU&t=4403s) | **Pendientes de investigación y escalabilidad** | Enumera los próximos pasos: lenguaje, frame system, predicción temporal, robótica y el manejo del tiempo continuo, además del financiamiento del proyecto. |
| [1:16:32](https://www.youtube.com/watch?v=9cjkDatLgVU&t=4592s) | **Autos autónomos, el caso del puente y heurísticas humanas** | Analiza por qué un auto autónomo fallaría ante un puente con un bote y cómo los humanos usan esquemas de alto nivel y bajan la velocidad cuando no los reconocen. |
| [1:20:18](https://www.youtube.com/watch?v=9cjkDatLgVU&t=4818s) | **Robots en la ficción y su papel en el cuidado** | Cierra con debate sobre cómo la ciencia ficción moldea la percepción de los robots y con el ejemplo de la madre de Wallace, que prefiere un robot para sentirse menos humillada en tareas de cuidado. |

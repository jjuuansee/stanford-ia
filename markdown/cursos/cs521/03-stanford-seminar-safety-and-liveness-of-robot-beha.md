# Stanford Seminar - Safety (and Liveness!) of Robot Behaviors

**CS521 — AI Safety Seminar** · Clase 3 de 8 · 57 min · [Ver en YouTube](https://www.youtube.com/watch?v=Mcc6wYfzNFY)

## Resumen

Charla de Hadas Kress-Gazit en el seminario de seguridad de IA de Stanford (CS521) sobre cómo formalizar la seguridad (safety) y la vitalidad (liveness) del comportamiento de robots mediante especificaciones. Recorre lógicas temporales como LTL y STL, la síntesis de controladores a partir de ellas, y ejemplos con robots modulares, Baxter y un escenario de evacuación con interacción humano-robot.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Safety y liveness, Especificaciones formales, Lógica temporal lineal (LTL), Lógica temporal de señal (STL), Síntesis reactiva (GR(1)), Verificación vs. síntesis, Monitoreo en tiempo de ejecución, Abstracción de percepción y proposiciones, Supuestos sobre el entorno, Control barrier functions, Ambigüedad del lenguaje natural vs. lógica, Seguridad percibida vs. seguridad real

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Mcc6wYfzNFY) | **Bienvenida y formato interactivo de la charla** | La oradora agradece la invitación, comenta el contexto post-pandemia y propone una charla interactiva con preguntas en cualquier momento. |
| [02:14](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=134s) | **Videos de fallas de robots reales** | Se muestran fallas en el DARPA Robotics Challenge, el DARPA Urban Challenge con el choque entre MIT y Cornell y un robot en un centro comercial. |
| [06:20](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=380s) | **Qué significa safety en robótica** | Se discute que safety no alcanza por sí sola, porque un robot quieto es seguro, y que hace falta también liveness, es decir, que el robot cumpla un objetivo. |
| [09:53](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=593s) | **Qué es una especificación y sus propiedades** | Se propone usar especificaciones abstractas pero computables que capturen propiedades como safety y liveness sin escribir la implementación. |
| [12:27](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=747s) | **Verificación, síntesis y explicaciones** | Se define verificación como probar que un sistema cumple una propiedad y síntesis como generar un sistema correcto por construcción, además de usar especificaciones para explicar fallas. |
| [16:04](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=964s) | **Lógica temporal lineal (LTL) explicada** | Se repasa la lógica proposicional, se agregan operadores temporales como eventually y always y se explica la diferencia entre tiempo explícito y pasos discretos. |
| [21:17](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=1277s) | **Robots modulares s'mores y anclaje de propiedades** | Se presentan módulos robóticos reconfigurables que usan una biblioteca de configuraciones y gaits, con proposiciones ancladas a percepción y a controladores de bajo nivel. |
| [25:54](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=1554s) | **Ruido de sensores y lógicas probabilísticas** | Se discute cómo tratar detecciones con incertidumbre, mencionando MDPs y verificación probabilística con modelos de ruido de sensores. |
| [29:31](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=1771s) | **Síntesis GR(1) y detección previa de fallas** | Se explica que el fragmento GR(1) es más escalable y que permite detectar de antemano combinaciones de eventos para las que no existe una configuración en la biblioteca. |
| [32:03](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=1923s) | **Límites: nada funciona siempre, todo es respecto a algo** | Se aclara que las garantías dependen de la abstracción elegida, y que fallas como la caída del wifi o batería agotada no aparecen si no están en el lenguaje de la especificación. |
| [34:39](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=2079s) | **Demo de Baxter con lenguaje natural y LTL** | Se muestra un robot Baxter que traduce instrucciones en inglés a LTL y ejecuta una secuencia que es correcta según la especificación pero no coincide con lo que la gente espera. |
| [38:52](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=2332s) | **Ambigüedad del lenguaje y seguridad percibida** | El público debate si el comportamiento es un problema de seguridad o de lenguaje, y la oradora distingue entre algo correcto según la especificación y algo que efectivamente se quiere. |
| [45:07](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=2707s) | **Especificaciones incompletas y supuestos sobre el entorno** | Se muestra cómo detectar supuestos implícitos, como que el bloque azul siga al alcance, y cómo preguntarle al usuario para completar la especificación. |
| [46:38](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=2798s) | **STL y eventos sobre señales continuas** | Se introduce STL, donde los predicados son funciones sobre señales continuas con operadores acotados en tiempo, y una extensión basada en eventos usando control barrier functions. |
| [49:43](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=2983s) | **Monitoreo en tiempo de ejecución con robots en pasillo** | Se muestra un demo con robots Anki Vector donde el robot advierte antes de violar la especificación temporal cuando aparecen agentes no controlados. |
| [53:51](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=3231s) | **Estudio de usuario de evacuación con robot guía** | Se comparan un comportamiento pasivo y uno activo para guiar personas a la salida, cambiando solo dos fórmulas STL, lo que muestra la flexibilidad de las especificaciones. |
| [56:24](https://www.youtube.com/watch?v=Mcc6wYfzNFY&t=3384s) | **Especificaciones formales para interacción humano-robot** | La oradora cierra planteando qué forma deberían tener las especificaciones para HRI, con preguntas abiertas sobre proposiciones, probabilidades y recompensas. |

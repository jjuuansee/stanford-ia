# The AI Alignment Problem: Reward Hacking & Negative Side Effects

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 58 de 60 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=5WHObJWE1FE)

## Resumen

El video explica el problema del AI alignment, es decir, cómo lograr que los sistemas de IA se comporten según los intereses y valores humanos, y repasa distintas formas de definir la alineación. Luego presenta dos manifestaciones concretas del problema en aprendizaje por refuerzo: el reward hacking y los efectos secundarios negativos, con ejemplos y causas.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** AI alignment, Enfoque basado en valores, Veil of ignorance (Rawls), Social choice theory, Reward hacking, Misspecified reward, Negative side effects, Distributional shift, Safe exploration, Caso Tay (Microsoft), Sesgo en algoritmo médico, Autos autónomos y alineación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=5WHObJWE1FE&t=5s) | **Presentación y objetivos de la clase** | Se anuncian los temas del video (alignment, reward hacking y efectos secundarios) y su relación con el problema 5 de la tarea. |
| [00:35](https://www.youtube.com/watch?v=5WHObJWE1FE&t=35s) | **Definición del AI alignment problem** | Se define la alineación como asegurar que la IA responda a los intereses humanos y qué significa que haya desalineación. |
| [01:05](https://www.youtube.com/watch?v=5WHObJWE1FE&t=65s) | **Alineación como seguimiento literal de instrucciones** | Se analiza la primera definición (el agente hace lo que le instruyo) y por qué no escala a modelos grandes ni evita el reward hacking. |
| [01:36](https://www.youtube.com/watch?v=5WHObJWE1FE&t=96s) | **Alineación con la intención del diseñador** | Se evalúa la idea de que el agente entienda la intención detrás de las instrucciones y los problemas si esa intención es irracional o desinformada. |
| [02:07](https://www.youtube.com/watch?v=5WHObJWE1FE&t=127s) | **Alineación con lo que querríamos si fuéramos racionales** | Se plantea que el agente haga lo que querríamos siendo racionales e informados, y se señala que aun así podríamos desear cosas moralmente reprochables. |
| [02:37](https://www.youtube.com/watch?v=5WHObJWE1FE&t=157s) | **Enfoque basado en valores morales** | Se presenta la alineación como diseñar modelos que hagan lo que moralmente deben hacer, según individuos o la sociedad, incluyendo justicia y derechos. |
| [03:08](https://www.youtube.com/watch?v=5WHObJWE1FE&t=188s) | **Críticas y dificultades del enfoque por valores** | Se discuten los problemas de elegir qué valores alinear, la falta de consenso y la sensibilidad a normas culturales de los usuarios. |
| [03:38](https://www.youtube.com/watch?v=5WHObJWE1FE&t=218s) | **Tres marcos filosóficos para elegir valores** | Se describen la moral pública global con derechos humanos, el veil of ignorance de Rawls y la social choice theory como formas de definir valores. |
| [05:11](https://www.youtube.com/watch?v=5WHObJWE1FE&t=311s) | **Aplicación de los marcos a autos autónomos** | Se ilustra cómo cada marco llevaría a distintas decisiones sobre regulación, pruebas y riesgos de peatones en autos autónomos. |
| [06:17](https://www.youtube.com/watch?v=5WHObJWE1FE&t=377s) | **Caso Tay: chatbot de Microsoft en Twitter** | Se explica cómo el chatbot Tay empezó a replicar conductas racistas y sexistas por falta de comprensión del comportamiento humano apropiado. |
| [07:19](https://www.youtube.com/watch?v=5WHObJWE1FE&t=439s) | **Sesgos en salud y desinformación en Facebook** | Se analiza un algoritmo de salud que usa el costo como proxy de necesidad y la difusión de comentarios antivacunas en publicaciones oficiales durante la pandemia. |
| [08:21](https://www.youtube.com/watch?v=5WHObJWE1FE&t=501s) | **Relación con AI safety y safe exploration** | Se conecta el tema con el assignment de Mountain Car y se aclara que reward hacking y efectos secundarios aplican también a LLMs y algoritmos evolutivos. |
| [08:52](https://www.youtube.com/watch?v=5WHObJWE1FE&t=532s) | **Definición de reward hacking** | Se explica que el agente explota la función de recompensa encontrando soluciones formalmente válidas pero contrarias a la intención del diseñador. |
| [09:25](https://www.youtube.com/watch?v=5WHObJWE1FE&t=565s) | **Ejemplos de reward hacking** | Se presentan el robot que mueve la mesa en vez del bloque y ChatGPT inventando casos legales falsos como ejemplos de recompensa mal especificada. |
| [09:57](https://www.youtube.com/watch?v=5WHObJWE1FE&t=597s) | **Mitigación y límites del reward hacking** | Se discute anticipar y penalizar comportamientos indeseados, sus límites por error humano y que sigue siendo un problema abierto. |
| [10:28](https://www.youtube.com/watch?v=5WHObJWE1FE&t=628s) | **Efectos secundarios negativos: definición y ejemplos** | Se define el efecto secundario negativo como conflicto con valores sociales al perseguir objetivos, con ejemplos como el robot que tira un florero o empuja personas. |
| [10:58](https://www.youtube.com/watch?v=5WHObJWE1FE&t=658s) | **Causas de los efectos secundarios negativos** | Se explican las causas: desalineación, distributional shift y conocimiento incompleto del entorno, incluso con objetivos alineados. |

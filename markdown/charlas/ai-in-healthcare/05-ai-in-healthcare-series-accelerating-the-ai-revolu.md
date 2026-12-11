# AI in Healthcare Series: Accelerating the AI Revolution in Medicine, with Peter Lee, Microsoft

**AI in Healthcare** · Clase 5 de 16 · 50 min · [Ver en YouTube](https://www.youtube.com/watch?v=4shJQtkL3Ms)

## Resumen

Peter Lee, presidente de Microsoft Research, conversa con Matt Lungren y Justin Norden sobre el estado de la IA en medicina, a partir de su libro de 2023 y de su serie de podcasts de seguimiento. Se repasan modelos de razonamiento y post-training, la evaluación de agentes, el diagnóstico secuencial, las herramientas de documentación clínica y su impacto en costos y calidad, y el posible cambio en la especialización médica.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** post-training, inference-time compute, evaluación de agentes, diagnóstico secuencial, agentes multiagente, documentación clínica ambient, calidad y quality measures, upcoding, interoperabilidad FHIR, Cosmos (Epic), especialización médica, portal del paciente con IA

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4shJQtkL3Ms) | **Presentación de Peter Lee y su trayectoria** | Los anfitriones presentan a Peter Lee, presidente de Microsoft Research, y su libro de 2023 sobre IA en medicina. |
| [01:17](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=77s) | **Lanzamiento de Grok y benchmarks de modelos** | Se comenta el lanzamiento de un nuevo modelo, su desempeño en benchmarks multimodales y la controversia alrededor de su empresa. |
| [03:22](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=202s) | **Post-training e inference-time compute como frontera** | Se discute por qué la investigación se desplaza del preentrenamiento hacia el post-training y el cómputo en tiempo de inferencia, y el rol de un buen modelo base. |
| [05:28](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=328s) | **Límites de los benchmarks y evaluación de modelos** | Se debate si los benchmarks son una buena medida, la idea de Goodhart y el enfoque psicométrico ADeLe de Microsoft Research para evaluar modelos. |
| [07:31](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=451s) | **Agentes como colaboradores: memoria y herramientas** | Se compara evaluar un modelo con evaluar un becario y se mencionan carencias como la memoria y el uso de herramientas. |
| [10:07](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=607s) | **Agentes de larga duración y RL para tareas complejas** | Se plantea si el reinforcement learning sobre tareas concretas puede mejorar agentes que completan trabajos largos sin desviarse. |
| [11:10](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=670s) | **Healthcare agent orchestrator en tumor boards** | Se describe el orquestador de agentes para reuniones de tumor board y sus limitaciones como ciudadano de segunda clase en la reunión. |
| [13:17](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=797s) | **Modelos especializados vs. un superagente integrado** | Se debate si conviene un sistema de agentes especializados o un modelo integrador, con ejemplos como la detección de nódulos pulmonares. |
| [14:51](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=891s) | **Diagnóstico secuencial y evaluación económica** | Se presenta el trabajo del equipo MAI sobre diagnóstico secuencial, donde el modelo pide estudios con una penalización por costo. |
| [18:03](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=1083s) | **Qué se optimiza al evaluar modelos clínicos** | Se discute que el hospital no siempre busca el camino de menor costo y que elegir qué evaluar define los resultados. |
| [19:35](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=1175s) | **Notas clínicas automáticas, facturación y fraude** | Se analiza cómo la documentación automatizada puede afectar la codificación, el ciclo de ingresos y la auditoría, incluido el riesgo de fraude. |
| [21:38](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=1298s) | **Medidas de calidad y costo de las herramientas ambient** | Se señala que las herramientas de escucha ambiental hoy son un costo para las organizaciones y que las medidas de calidad podrían dar retorno económico. |
| [23:46](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=1426s) | **Carga cognitiva sobre los proveedores de salud** | Peter Lee critica que las políticas y la tecnología han recargado a médicos y enfermeros, y que hay que repartir mejor esa carga. |
| [25:49](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=1549s) | **Adopción de IA en la práctica clínica y chatEHR** | Se describe la rápida adopción de herramientas de documentación y el proyecto chatEHR de Stanford, con capacitación y conexión a los registros clínicos. |
| [28:26](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=1706s) | **Registros de cáncer y experiencia de Providence** | Se relata cómo GPT-4 permitió recrear en una semana un trabajo de extracción de datos para registros de cáncer que antes requería decenas de enfermeros. |
| [33:08](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=1988s) | **Segunda opinión con IA y confianza de pacientes** | Se debate cuándo será esperable que los médicos usen IA como segunda opinión y cómo la alfabetización de pacientes presiona la confianza. |
| [36:47](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=2207s) | **Portal del paciente y comprensión de resultados** | Se plantea que los pacientes podrán conversar con sus historias clínicas para entender resultados, y se revisa la asimetría de información. |
| [39:23](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=2363s) | **Revisión del libro y serie de podcasts de seguimiento** | Peter Lee explica que en lugar de un segundo libro hicieron una serie de 12 podcasts con actores de campo y temas de negocio y tecnología. |
| [40:58](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=2458s) | **¿Desaparecerá la especialización médica?** | Se debate si la IA reforzará al generalista o si seguirá aumentando la cantidad de especialidades, con el ejemplo de la agronomía. |
| [47:13](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=2833s) | **Valor en diagnóstico, intervención y prevención** | Se discute si el valor económico se moverá hacia el diagnóstico temprano o seguirá concentrado en la intervención, y el cambio de foco de la investigación tecnológica. |
| [49:50](https://www.youtube.com/watch?v=4shJQtkL3Ms&t=2990s) | **Cierre y agradecimientos** | Los anfitriones agradecen a Peter Lee y anuncian que el hilo de conversaciones sobre IA en salud continuará. |

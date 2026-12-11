# Guest Lecture: Joseph Jay Williams

**CS329H — Machine Learning from Human Preferences (Otoño 2024)** · Clase 8 de 8 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=HFrCySzH9QI)

## Resumen

Charla invitada de Joseph Jay Williams sobre cómo transformar los puntos de contacto cotidianos (mails, mensajes, explicaciones, interfaces con LLMs) en intervenciones inteligentes que se prueban y mejoran continuamente mediante experimentación adaptativa. Presenta herramientas como ABScribe y Eustress, la idea de comparaciones A/B cualitativas y combinar juicio humano con modelos bayesianos. En la segunda mitad analiza multi-armed bandits con Thompson sampling, sus problemas de inferencia (falsos positivos y poca potencia) y propone TS-Postdiff junto con tests estadísticos adaptados al algoritmo.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** adaptive experimentation, AdapComp, A/B testing cualitativo, multi-armed bandit, Thompson sampling, modelo Beta-Bernoulli, contextual bandits, Epsilon-Thompson sampling, TS-Postdiff, algorithm-induced test statistic, falsos positivos y power, elicitación de creencias humanas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HFrCySzH9QI) | **Objetivos de la charla y mensaje compartible** | Williams presenta sus recursos y pide que cada asistente se lleve un mensaje compartible y una acción concreta. |
| [01:39](https://www.youtube.com/watch?v=HFrCySzH9QI&t=99s) | **Coaching de cambio de comportamiento e intervenciones inteligentes** | Plantea la visión de coaches inteligentes hacia 2034 y las tres líneas de trabajo: herramientas de experimentación adaptativa, intervenciones personalizadas y ciencia acelerada. |
| [04:49](https://www.youtube.com/watch?v=HFrCySzH9QI&t=289s) | **El framework AdapComp en mensajes, mails y LLMs** | Muestra cómo convertir mensajes de texto, emails, sitios web y respuestas de LLMs en componentes que se prueban y se adaptan con A/B testing. |
| [08:25](https://www.youtube.com/watch?v=HFrCySzH9QI&t=505s) | **Poder estadístico y A/B testing cualitativo** | Responde a la objeción sobre poca data proponiendo comparaciones A/B cualitativas y 'thought A/B experiments' cuando no hay muestras grandes. |
| [11:05](https://www.youtube.com/watch?v=HFrCySzH9QI&t=665s) | **Aleatorización ponderada según creencias** | Explica asignar versiones con probabilidad proporcional a la creencia de que son mejores, en lugar de 100/0 o 50/50, y debate cómo fijar esas probabilidades. |
| [18:51](https://www.youtube.com/watch?v=HFrCySzH9QI&t=1131s) | **ABScribe y experimento Eustress** | Describe la herramienta ABScribe para generar variantes con LLMs y el experimento sobre mensajes de estrés que mejoró notas cerca de 4%. |
| [25:09](https://www.youtube.com/watch?v=HFrCySzH9QI&t=1509s) | **Combinar datos cuantitativos con juicio humano** | Discute usar juicios subjetivos y enfoques bayesianos para estimar probabilidades, y la dificultad de que las personas cuantifiquen creencias. |
| [30:22](https://www.youtube.com/watch?v=HFrCySzH9QI&t=1822s) | **Bandits, Thompson sampling y modelo Beta-Bernoulli** | Formaliza el problema como multi-armed bandit y muestra cómo las distribuciones Beta se actualizan y Thompson sampling estima la probabilidad de que un brazo sea mejor. |
| [37:42](https://www.youtube.com/watch?v=HFrCySzH9QI&t=2262s) | **Formalizar creencias humanas como pseudo-observaciones** | Propone traducir probabilidades de expertos y novatos a éxitos y fracasos ficticios, ponderarlos y robustecerlos frente a manipulación y HIPO. |
| [44:35](https://www.youtube.com/watch?v=HFrCySzH9QI&t=2675s) | **Intervenciones personalizadas y LLM como thought partner** | Repasa trabajos sobre mensajes de SMS, historias contextualizadas con LLMs y la interfaz Spark para generar mensajes contra la procrastinación. |
| [48:18](https://www.youtube.com/watch?v=HFrCySzH9QI&t=2898s) | **Contextual bandits y minorías estadísticas** | Muestra cómo el efecto promedio puede perjudicar a un subgrupo y cómo asignar adaptativamente por contexto mejora resultados y potencia. |
| [53:35](https://www.youtube.com/watch?v=HFrCySzH9QI&t=3215s) | **Epsilon-Thompson sampling y análisis de datos adaptativos** | Introduce mezclar exploración uniforme con Thompson sampling y el uso de un test estadístico adaptado al algoritmo. |
| [58:50](https://www.youtube.com/watch?v=HFrCySzH9QI&t=3530s) | **Falsos positivos y baja potencia de Thompson sampling** | Explica con el test Wald Z por qué Thompson sampling infla falsos positivos y reduce la power, y cómo el algorithm-induced test corrige los umbrales. |
| [1:05:33](https://www.youtube.com/watch?v=HFrCySzH9QI&t=3933s) | **TS-Postdiff y cierre** | Presenta TS-Postdiff, que define epsilon según la probabilidad de que la diferencia sea chica, compara power entre algoritmos y cierra con las conclusiones. |

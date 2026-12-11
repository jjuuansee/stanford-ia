# Future of Model Understanding

**XAI-WS — Machine Learning Explainability Workshop** · Clase 5 de 5 · 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=2HUYwCflwI8)

## Resumen

Charla final de una serie sobre explicabilidad de ML que repasa problemas abiertos: métodos post-hoc más confiables (con incertidumbre), garantías teóricas, evaluación empírica y similitud entre explicaciones. También cubre la relación de la interpretabilidad con robustez, fairness y privacidad, y cierra con interfaces interactivas y la presión regulatoria por entender modelos.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** LIME, SHAP, Perturbaciones y número mínimo necesario, Inestabilidad e inconsistencia de explicaciones, LIME y SHAP bayesianos, Intervalos de incertidumbre en feature importance, Ejemplos adversarios, Counterfactual explanations, Fairness y explicaciones, Privacidad diferencial, Prototipos y attention weights, TalkToModel (interfaz en lenguaje natural), Benchmarks para explicaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2HUYwCflwI8) | **Agenda de problemas abiertos en explicabilidad** | Se presenta el temario de la charla y se anticipa que muchas áreas siguen siendo líneas de investigación activas. |
| [00:37](https://www.youtube.com/watch?v=2HUYwCflwI8&t=37s) | **Limitaciones de los métodos post-hoc: inestabilidad e inconsistencia** | Se repasan los problemas de LIME y otros métodos: son inestables, inconsistentes, frágiles y poco fieles al modelo. |
| [01:41](https://www.youtube.com/watch?v=2HUYwCflwI8&t=101s) | **Cuántas perturbaciones alcanzan para converger** | Se discute el costo de consultar modelos complejos muchas veces y la necesidad de encontrar el mínimo de perturbaciones para una explicación estable. |
| [02:43](https://www.youtube.com/watch?v=2HUYwCflwI8&t=163s) | **LIME y SHAP bayesianos con intervalos de incertidumbre** | Se propone una versión bayesiana de LIME y SHAP que da intervalos de confianza en vez de un único valor de importancia, calculados en forma cerrada. |
| [05:20](https://www.youtube.com/watch?v=2HUYwCflwI8&t=320s) | **Garantías de confianza y muestreo inteligente** | Se deriva cuántas perturbaciones hacen falta para una confianza definida por el usuario y se consultan solo los puntos donde el modelo de explicación está más incierto. |
| [06:55](https://www.youtube.com/watch?v=2HUYwCflwI8&t=415s) | **Explicaciones provablemente robustas y garantías combinadas** | Se plantea como problema abierto construir explicaciones que sean provablemente robustas a ataques adversarios o que garanticen varias propiedades a la vez. |
| [07:56](https://www.youtube.com/watch?v=2HUYwCflwI8&t=476s) | **Análisis teórico: cuándo las explicaciones capturan el modelo** | Se plantea caracterizar bajo qué condiciones un método post-hoc captura el comportamiento del modelo y cuándo los prototipos y attention weights son significativos o espurios. |
| [09:33](https://www.youtube.com/watch?v=2HUYwCflwI8&t=573s) | **Evaluación empírica de correctitud y utilidad** | Se señala la falta de benchmarks, estándares y estudios con usuarios para saber qué métodos son correctos o útiles, y que hay aún menos trabajo sobre modelos inherentemente interpretables. |
| [11:08](https://www.youtube.com/watch?v=2HUYwCflwI8&t=668s) | **Similitudes y diferencias entre métodos de explicación** | Se propone cuantificar cuándo métodos con definiciones distintas de explicación (reglas, importancias, prototipos) producen salidas parecidas o diferentes. |
| [12:45](https://www.youtube.com/watch?v=2HUYwCflwI8&t=765s) | **Más allá de la clasificación: LLMs, RL y GNNs** | Se plantea que la interpretabilidad en LLMs, modelos fundacionales, reinforcement learning y graph neural networks casi no tiene estudios sobre su corrección o utilidad. |
| [14:19](https://www.youtube.com/watch?v=2HUYwCflwI8&t=859s) | **Interpretabilidad, robustez y los counterfactuals como adversarios** | Se pregunta si los modelos con capas de prototipos son más robustos y se muestra que los counterfactuals generados se parecen a ejemplos adversarios, con una frontera difusa entre ambos. |
| [16:26](https://www.youtube.com/watch?v=2HUYwCflwI8&t=986s) | **Fairness: explicaciones para detectar sesgos** | Se cuestiona que se suela afirmar que las explicaciones detectan sesgos sin evidencia, y se pregunta cómo se comparan la fairness de modelos interpretables y de modelos comunes. |
| [18:32](https://www.youtube.com/watch?v=2HUYwCflwI8&t=1112s) | **Privacidad y riesgos de exponer explicaciones** | Se analiza que las explicaciones exponen información del modelo y del dataset, y se propone estudiar ataques de privacidad y si la privacidad diferencial ayuda a mitigarlos. |
| [20:07](https://www.youtube.com/watch?v=2HUYwCflwI8&t=1207s) | **Nuevas herramientas e interfaces para entender modelos** | Se argumenta que las APIs y visualizaciones no sirven igual para policymakers o médicos, y que hacen falta interfaces nuevas y benchmarks compartidos. |
| [21:12](https://www.youtube.com/watch?v=2HUYwCflwI8&t=1272s) | **Demo de TalkToModel: chatear con el modelo** | Se muestra una interfaz en lenguaje natural para consultar predicciones, importancia de features y explicaciones, motivada por pedidos de hospitales y practicantes. |
| [23:50](https://www.youtube.com/watch?v=2HUYwCflwI8&t=1430s) | **Presión regulatoria y necesidad de entender modelos** | Se explica que el auge de la comprensión de modelos viene del despliegue en salud y otros contextos de alto riesgo, y que regulaciones en Europa y EE.UU. la volverán un requisito. |
| [25:26](https://www.youtube.com/watch?v=2HUYwCflwI8&t=1526s) | **Un campo abierto para teóricos, algoritmistas y HCI** | Se destaca que la explicabilidad admite aportes desde la teoría, los métodos, la HCI y los trabajos interdisciplinarios. |
| [26:32](https://www.youtube.com/watch?v=2HUYwCflwI8&t=1592s) | **Cierre, preguntas y recursos** | Se cierra la charla, se abre el espacio de preguntas y se comparten tutoriales y recursos de la Trustworthy ML Initiative. |

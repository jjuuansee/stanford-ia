# Stanford Seminar - Challenges in AI Safety: A Perspective from an Autonomous Driving Company

**CS521 — AI Safety Seminar** · Clase 8 de 8 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=N5ts_HdOLMU)

## Resumen

Charla de Motional, empresa de vehículos autónomos, sobre los desafíos de seguridad en IA aplicada a la conducción autónoma. El orador explica por qué la seguridad de los componentes de aprendizaje es difícil de verificar, cómo se diseñan la pila de software y los métodos de testeo, y qué líneas de investigación considera prometedoras, como la incertidumbre calibrada, el adaptive stress testing y la cuantificación del riesgo.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Modelo V en ingeniería de seguridad, Safety case, ISO 26262 y funcional safety, SOTIF (ISO 21448), Fragilidad de redes neuronales fuera de distribución, Opacidad de redes neuronales, Calibración de incertidumbre, Adaptive stress testing, Reachability analysis, Stochastic MPC, Positive risk balance, Value at Risk aplicado a colisiones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=N5ts_HdOLMU) | **Presentación del orador y de Motional** | Se presenta Motional como OEM de vehículos autónomos asociado con Hyundai, y se repasa la trayectoria profesional del orador en sistemas críticos. |
| [04:29](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=269s) | **Por qué la autonomía nivel 4-5 no está resuelta** | Se critica la afirmación de que la conducción autónoma estaba resuelta y se presenta la agenda de la charla. |
| [05:32](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=332s) | **Ingeniería de seguridad frente a componentes de IA** | Se explica cómo la introducción de componentes de aprendizaje cambia los procesos clásicos de ingeniería de seguridad. |
| [07:39](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=459s) | **Fallas de software históricas y mal uso** | Se describen casos como la aceleración no intencionada de Toyota, el apagón del noreste de 2003 y el bot Tay de Microsoft. |
| [09:12](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=552s) | **Modelo V y safety case tradicional** | Se presenta el modelo V de diseño, verificación y validación, y el safety case que justifica que el riesgo es aceptable. |
| [10:53](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=653s) | **Requisitos y verificación de componentes de IA** | Se discute qué significa escribir un requisito de seguridad para una red neuronal y por qué es difícil verificarla como software convencional. |
| [13:37](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=817s) | **ISO 26262 frente a ISO 21448 (SOTIF)** | Se explica que ISO 26262 cubre la seguridad funcional pero no alcanza para componentes de IA, y que ISO 21448 aborda la seguridad de la funcionalidad prevista. |
| [14:41](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=881s) | **Fallas por condiciones del entorno en sensores** | Se muestran ejemplos como el sol dando de frente a la cámara o carteles alterados, que pueden hacer fallar el sistema aunque el hardware y el software estén bien diseñados. |
| [16:18](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=978s) | **Fragilidad, opacidad y espacio de entrada intratable** | Se analizan la brittleness de la IA con el ejemplo del gato, la opacidad de las redes, el espacio de estados intratable y las salidas probabilísticas. |
| [19:29](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=1169s) | **Validación con simulación, pista cerrada y ruta** | Se resumen los desafíos específicos de conducción autónoma y las tres formas de testeo: simulación, pista cerrada y evaluación en vía pública. |
| [21:34](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=1294s) | **Arquitectura sense-plan-act y sensores** | Se describe la pila de software en sense, plan y act, con cámaras, LiDAR y radar, y el rol del mapa semántico y la localización. |
| [26:22](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=1582s) | **Percepción, predicción y planificación de trayectorias** | Se explica cómo la red de percepción genera objetos rastreados, cómo se predicen sus estados futuros y cómo el planificador genera la trayectoria y los comandos de control. |
| [29:35](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=1775s) | **Propagación de errores dentro de la pila** | Se muestra cómo errores de localización, mapa y percepción llegan al planificador, que debe tomar decisiones seguras con información imperfecta. |
| [32:42](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=1962s) | **IA con conciencia de incertidumbre** | Se propone que las redes detecten cuándo una entrada puede clasificarse mal, con calibración confiable y no solo la salida del softmax. |
| [34:51](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=2091s) | **Adaptive stress testing para encontrar fallas** | Se presenta el adaptive stress testing como método de caja negra con un agente de RL que perturba variables para hallar secuencias que llevan a colisiones. |
| [37:32](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=2252s) | **Cuatro fuentes de incertidumbre en conducción** | Se describen la incertidumbre multimodal, de existencia, de tracking y de clasificación, con ejemplos de Las Vegas. |
| [40:41](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=2441s) | **Costo de colisión y transferencia de energía cinética** | Se explica por qué la severidad de un choque depende de la energía cinética transferida y cómo la incertidumbre en posición, velocidad y rumbo afecta ese cálculo. |
| [42:49](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=2569s) | **Reachability analysis y máxima autoridad de control** | Se presentan los estados alcanzables de los agentes como método para detectar colisiones, con el desafío de que sea computacionalmente eficiente. |
| [45:54](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=2754s) | **Stochastic MPC y planificación bajo incertidumbre** | Se explica cómo incorporar múltiples futuros posibles en la optimización de MPC con restricciones probabilísticas, y se menciona el enfoque con POMDPs. |
| [49:09](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=2949s) | **Positive risk balance y cuantificación del riesgo** | Se discute el concepto de balance de riesgo positivo, comparado con el juramento hipocrático, y la falta de métricas aceptadas para medir el riesgo de un vehículo autónomo. |
| [50:48](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=3048s) | **Severidad, frecuencia y Value at Risk en AV** | Se presenta el trabajo con Allstate que combina severidad y frecuencia de colisiones y adapta el Value at Risk de finanzas, junto con las limitaciones de datos por la cola larga de la distribución. |
| [54:37](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=3277s) | **Norma cuantitativa de riesgo propuesta en Suecia** | Se describe una propuesta de norma de riesgo cuantitativa que agrupa las colisiones por niveles de severidad y podría combinarse con el VaR. |
| [55:42](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=3342s) | **Seguridad percibida y comunicación expresiva con peatones** | Se muestra un estudio en realidad virtual sobre cómo el vehículo puede transmitir intenciones, por ejemplo con desaceleración expresiva, para dar confianza a los peatones. |
| [58:18](https://www.youtube.com/watch?v=N5ts_HdOLMU&t=3498s) | **Cierre y pregunta sobre validez de la simulación** | El orador cierra la charla afirmando que la conducción autónoma no está resuelta y responde que el equipo está haciendo un estudio de correlación entre simulación y datos reales. |

# Overview and Motivation for Explainability

**XAI-WS — Machine Learning Explainability Workshop** · Clase 1 de 5 · 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=_DYQdP_F-LA)

## Resumen

Charla introductoria de un workshop sobre explicabilidad en ML. Explica por qué hace falta entender los modelos cuando se usan en decisiones de alto impacto (salud, justicia, finanzas) y no tanto en recomendaciones de bajo riesgo, y muestra casos como debugging, detección de sesgos, recurso para personas afectadas y vetting regulatorio. Cierra presentando las dos grandes estrategias: modelos interpretables y explicaciones post-hoc.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** explicabilidad e interpretabilidad (XAI), modelos inherentemente interpretables, explicaciones post-hoc, caja negra (black box), trade-off accuracy-interpretabilidad, distribution shift entre train y test, fairness y sesgos, derecho a explicación (GDPR), recurso (recourse), debugging y features espurias, vetting regulatorio de modelos, frontera lineal vs no lineal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_DYQdP_F-LA) | **Agenda y organización del workshop** | El expositor presenta el programa del día en cuatro sesiones, con los horarios de cada bloque y los breaks. |
| [02:13](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=133s) | **Dónde se usa ML y cuándo hace falta entenderlo** | Se repasan aplicaciones de ML en salud, justicia, finanzas y redes sociales, y se discute si todas necesitan interpretabilidad, con el ejemplo de las recomendaciones de bajo impacto. |
| [07:24](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=444s) | **Por qué la accuracy no alcanza** | Se explica que los datos de train y test pueden no representar el despliegue real y que criterios como fairness, derecho a explicación y fallas seguras son difíciles de cuantificar. |
| [11:06](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=666s) | **Explicaciones para generar conocimiento científico** | Responde una pregunta sobre usar explicaciones para aprender del modelo en ciencia, advirtiendo que puede haber correlaciones espurias. |
| [13:14](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=794s) | **Debugging: el husky y la nieve** | Un clasificador de perros acierta mirando el fondo nevado en lugar del animal, lo que muestra cómo la explicación permite detectar features espurias. |
| [14:54](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=894s) | **Detección de sesgos en fianzas judiciales** | Un modelo que predice si liberar a un acusado usa raza y género, y la explicación permite al juez detectar ese sesgo, aclarando que no se respalda ese uso. |
| [16:28](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=988s) | **Recurso para personas con préstamo denegado** | Se muestra que decirle a un solicitante qué cambiar para obtener el préstamo le da información accionable, y que esto aparece en legislaciones como GDPR. |
| [17:29](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=1049s) | **Confianza clínica y vetting regulatorio** | Se explica cómo un médico o un regulador como la FDA puede usar la explicación para decidir cuándo confiar en un modelo o si está listo para desplegarse, y se resumen los stakeholders beneficiados. |
| [20:05](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=1205s) | **Dos estrategias: modelos interpretables o post-hoc** | Se distinguen los modelos inherentemente interpretables, como regresiones y árboles chicos, de las explicaciones post-hoc aplicadas a modelos ya entrenados. |
| [22:40](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=1360s) | **Debate: interpretable vs post-hoc y su trade-off** | Con aportes de la audiencia se discute cuándo conviene cada enfoque, y se muestra que en datos complejos los modelos simples pierden accuracy frente a random forest o redes profundas. |
| [25:17](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=1517s) | **Cuándo alcanza un modelo simple: ejemplo 2D** | Con un dataset 2D casi linealmente separable un modelo lineal basta, mientras que una frontera muy curva justifica un modelo complejo con explicaciones post-hoc. |
| [26:22](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=1582s) | **Falta de datos y modelos de caja negra de terceros** | Un hospital puede no tener datos propios para entrenar y depender de un modelo propietario, lo que deja solo las explicaciones post-hoc como opción. |
| [27:27](https://www.youtube.com/watch?v=_DYQdP_F-LA&t=1647s) | **Plan de temas de la charla** | Se anuncia el recorrido de la charla: modelos interpretables, métodos post-hoc, evaluación empírica y teórica, y direcciones de investigación futuras. |

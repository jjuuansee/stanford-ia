# Model-based Preference Optimization

**CS329H — Machine Learning from Human Preferences (Otoño 2024)** · Clase 3 de 8 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=7i6WsIzZaeo)

## Resumen

Clase sobre metric elicitation: cómo elegir, junto con los stakeholders, la métrica de evaluación (costos asimétricos de falsos positivos y falsos negativos) en problemas de clasificación binaria. Se conecta preference learning con active learning, explotando la geometría de la matriz de confusión para reducir el problema a una búsqueda binaria con garantías de query complexity. Se mencionan extensiones con ruido (bisección probabilística), el desafío de la interfaz humana y ejemplos como el Netflix Prize y COMPAS.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** metric elicitation, active learning, query complexity, matriz de confusión, falsos positivos y falsos negativos, métricas ponderadas, clasificador por umbral, frontera de Pareto / curva ROC, búsqueda binaria, bisección probabilística, utility estimation, fairness e impossibility results

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7i6WsIzZaeo) | **Repaso: utilidad, preferencias y active learning** | Se resume el marco de utility maximization y la clase anterior sobre active learning, y se justifica su valor porque las personas se cansan de responder preguntas. |
| [06:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=360s) | **Foco de hoy: elegir métricas de clasificación** | Se presenta el caso acotado de elicitar costos relativos de errores en clasificación binaria, donde se puede cuantificar cuántas consultas hacen falta. |
| [08:15](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=495s) | **Errores asimétricos y elección de modelo** | Con tres modelos con distinta accuracy, falsos positivos y falsos negativos, se discute qué modelo elegir según el contexto médico o judicial. |
| [16:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=960s) | **La métrica no es una elección libre** | Se argumenta que la métrica o función de utilidad condiciona qué se valora, y que las métricas ponderadas vuelven infinito el espacio de opciones. |
| [21:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=1260s) | **Netflix Prize: RMSE no era la métrica correcta** | El RMSE ganó la competencia pero no mejoraba el ranking top-N que importaba, y además Netflix no usó los algoritmos ganadores por su costo de cómputo. |
| [28:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=1680s) | **COMPAS y los límites de la fairness** | Northpointe y ProPublica usaron distintas métricas de fairness y llegaron a conclusiones opuestas, lo que motivó los resultados de imposibilidad. |
| [33:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=1980s) | **Metric elicitation: planteo y métricas lineales** | Se propone usar a los stakeholders para elegir la métrica y se plantea la métrica lineal como un peso relativo entre falsos positivos y falsos negativos. |
| [36:30](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=2190s) | **Matriz de confusión y clasificador óptimo** | Se define la matriz de confusión y se muestra que el clasificador óptimo, incluso con pérdida ponderada, es un umbral sobre P(y\|x). |
| [47:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=2820s) | **Geometría: grados de libertad, ROC y frontera de Pareto** | Las matrices de confusión alcanzables forman un conjunto convexo con dos grados de libertad, y el óptimo de una métrica lineal queda en la frontera, dada por umbrales. |
| [56:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=3360s) | **Búsqueda binaria con comparaciones por pares** | Se reduce el problema a una búsqueda unidimensional sobre la frontera con preguntas por pares, bajo un supuesto de unimodalidad. |
| [1:02:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=3720s) | **Ruido, datos finitos y cotas de query complexity** | Se discute el efecto de datos finitos en la curva ROC y la cota log(1/ε) de consultas, que no se puede mejorar en el peor caso. |
| [1:06:30](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=3990s) | **Preguntas sobre la interfaz humana y la generalización** | Se debate que comparar a nivel poblacional exige stakeholders sofisticados y si la idea generaliza a otras fronteras de Pareto, algo que depende de la convexidad. |
| [1:16:30](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=4590s) | **Extensión con ruido: bisección probabilística** | Se esboza un segundo trabajo que busca el umbral por ejemplo individual con un prior sobre umbrales y una búsqueda probabilística, tratando al modelo como preentrenamiento y al umbral como preference tuning. |
| [1:21:00](https://www.youtube.com/watch?v=7i6WsIzZaeo&t=4860s) | **Resumen y próximos temas** | Se cierra con la idea de que elegir la métrica es una decisión importante y se anticipan bandits y mecanismos en próximas clases. |

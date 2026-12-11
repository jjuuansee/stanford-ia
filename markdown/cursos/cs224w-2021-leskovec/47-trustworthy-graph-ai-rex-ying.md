# Trustworthy Graph AI,  Rex Ying

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 47 de 47 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=O6eTvxWy07A)

## Resumen

Rex Ying presenta una clase sobre explainability (XAI) para redes neuronales de grafos (GNNs), dentro del tema más amplio de trustworthy graph learning. Explica el método post-hoc GNNExplainer, basado en máscaras optimizadas con información mutua, y cómo evaluar explicaciones cuando no hay ground truth, con métricas de fidelidad, estabilidad y complejidad.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** explainability (XAI), post-hoc vs ante-hoc, GNNExplainer, mutual information, máscaras continuas sobre aristas y features, fidelity+ y fidelity-, sufficiency y necessity, estabilidad de la explicación, saliency y gradientes, atención como explicación, PGExplainer, explicaciones counterfactual y model-level

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=O6eTvxWy07A) | **Presentación de Rex Ying y contexto del curso** | Leskovec presenta al ponente y ubica sus trabajos previos (GraphSAGE, sistemas de recomendación, generación de grafos) dentro del curso. |
| [01:39](https://www.youtube.com/watch?v=O6eTvxWy07A&t=99s) | **Trustworthy graph learning y mapa de la charla** | Se plantea el panorama de trustworthy AI (robustez, explainability, fairness, privacidad) y el desafío específico de la topología en grafos, junto con el plan de la charla. |
| [05:24](https://www.youtube.com/watch?v=O6eTvxWy07A&t=324s) | **Qué es XAI y el problema de la caja negra** | Se define explainability como la necesidad de entender qué partes del input determinan una predicción, y por qué eso genera confianza en los usuarios. |
| [07:27](https://www.youtube.com/watch?v=O6eTvxWy07A&t=447s) | **Modelos clásicos explicables como punto de partida** | Se repasan linear regression, dimension reduction con fronteras de decisión y decision trees como modelos que ya son interpretables, para intentar trasladar esas ideas a deep learning. |
| [13:20](https://www.youtube.com/watch?v=O6eTvxWy07A&t=800s) | **Principio común de explicación en CV, NLP y grafos** | Se muestra con ejemplos de saliency en imágenes y análisis de sentimiento que siempre se busca un subconjunto del input que explique la predicción, y que en grafos hay que sumar la estructura. |
| [15:57](https://www.youtube.com/watch?v=O6eTvxWy07A&t=957s) | **Por qué explicar: fenómeno científico vs modelo** | Se distingue entre explicar el fenómeno real (toxicidad de moléculas) y explicar por qué el modelo predice algo (aprobación de préstamos, fairness, transferencia y causalidad). |
| [21:43](https://www.youtube.com/watch?v=O6eTvxWy07A&t=1303s) | **Settings: instancia vs modelo, post-hoc vs ante-hoc** | Se describen las formulaciones de explicación por instancia o por modelo, intrínseca o post-hoc, y agnóstica o específica al modelo, con una pregunta del público sobre explicar el explainer. |
| [27:25](https://www.youtube.com/watch?v=O6eTvxWy07A&t=1645s) | **GNNExplainer: formulación post-hoc y objetivos** | Se presentan ejemplos de fraude, recomendación y clasificación de moléculas, y se fijan los objetivos: explicar cualquier red de message passing, con estructura y features. |
| [32:10](https://www.youtube.com/watch?v=O6eTvxWy07A&t=1930s) | **Objetivo de información mutua para explicar predicciones** | Se define la explicación como un subgrafo y un subconjunto de features que maximizan la información mutua con la predicción, y se simplifica a minimizar la entropía condicional. |
| [45:16](https://www.youtube.com/watch?v=O6eTvxWy07A&t=2716s) | **Máscaras continuas, baseline y regularización de tamaño** | Se relaja la búsqueda discreta con máscaras sigmoideas optimizadas por gradiente, se trata el caso de features con baseline y se agregan regularizadores para que la explicación sea concisa. |
| [53:14](https://www.youtube.com/watch?v=O6eTvxWy07A&t=3194s) | **Explicación por instancia y aplicación a node, link y graph** | Se aclara que la máscara es específica de cada instancia, se menciona PGExplainer como alternativa con red profunda, y se adapta el método a tareas de nodo, enlace y clasificación de grafos. |
| [56:26](https://www.youtube.com/watch?v=O6eTvxWy07A&t=3386s) | **Baselines: gradientes y atención** | Se comparan saliency basado en gradientes respecto del input y explicaciones por atención de GAT y transformers, señalando sus limitaciones como explicaciones desconectadas. |
| [58:31](https://www.youtube.com/watch?v=O6eTvxWy07A&t=3511s) | **Evaluación con ground truth en datos sintéticos** | Se usan datasets sintéticos con motifs conocidos (house, ciclos, grids) para medir si el método recupera la estructura correcta, y se observa que coincide con el ground truth. |
| [1:01:38](https://www.youtube.com/watch?v=O6eTvxWy07A&t=3698s) | **Evaluación sin ground truth: fidelidad, estabilidad y complejidad** | Se proponen las métricas fidelity+ y fidelity- para necesidad y suficiencia, se suman estabilidad y concisión, y se combinan en una media armónica con pesos ajustables. |
| [1:11:04](https://www.youtube.com/watch?v=O6eTvxWy07A&t=4264s) | **Resultados comparativos y dependencia del dataset** | Se muestran los trade-offs entre métodos en datasets de moléculas y de e-commerce, donde los rankings cambian según la tarea y los datos. |
| [1:13:11](https://www.youtube.com/watch?v=O6eTvxWy07A&t=4391s) | **Direcciones abiertas: counterfactual y model-level** | Se presentan explicaciones counterfactual para entender fronteras entre clases y explicaciones a nivel de modelo como áreas de investigación activa con pocos métodos. |
| [1:16:20](https://www.youtube.com/watch?v=O6eTvxWy07A&t=4580s) | **Conclusión y preguntas del público** | Se resumen los vínculos de explainability con robustez y fairness, y se discuten retos abiertos como la integración de feedback de expertos de dominio y la explicación de grafos dinámicos. |

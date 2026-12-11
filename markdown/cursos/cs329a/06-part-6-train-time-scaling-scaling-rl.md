# Part 6 · Train Time Scaling/Scaling RL

**CS329A — Self-Improving AI Agents** · Clase 6 de 9 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=yVnmHSAy3ck)

## Resumen

Clase sobre train time scaling y scaling de RL para mejorar el razonamiento matemático de los LLMs. Se recorren tres papers: STaR (bootstrap de rationales), DeepSeekMath con GRPO y DAPO, que estabiliza el RL con cadenas de razonamiento largas. Se discuten además los límites actuales: mejora el majority@K pero no el pass@K, y se sigue sin aprender bien de los fracasos.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** train time scaling, STaR, rationalization, GRPO, group baseline, advantage, DAPO, asymmetric clipping, dynamic sampling, token-level loss, entropy collapse, majority@K vs pass@K, verifiable rewards

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yVnmHSAy3ck) | **Introducción y motivación: modelos chicos en AIME** | Se presentan los tres papers de la clase y se muestra cómo modelos pequeños con train time scaling alcanzan alta accuracy en AIME. |
| [03:16](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=196s) | **Ideas clave y el loop de train time scaling** | Se contrastan pre-training, fine-tuning y test time scaling, y se define train time scaling como fine-tuning sobre outputs filtrados del propio modelo. |
| [05:54](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=354s) | **o1, verifiabilidad y compute en train vs test** | Las curvas de o1 muestran mejoras al escalar ambos tipos de compute, y se discute por qué funciona sobre todo en dominios verificables. |
| [07:28](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=448s) | **Patrones de razonamiento en modelos thinking** | Ejemplos de problem analysis, task decomposition y self-correction en cadenas de pensamiento, y en qué dominios mejora más el win rate. |
| [12:15](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=735s) | **Preguntas sobre balance test-time vs train-time** | Se debate el rol del verificador, el costo del test-time compute y cuándo conviene escalar train time. |
| [15:54](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=954s) | **STaR: motivación y algoritmo** | Se explica el loop de generar rationales, filtrar las correctas, rationalization con hint de la respuesta y fine-tuning iterativo. |
| [21:09](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=1269s) | **Supuestos y limitaciones de STaR** | Discusión sobre la calidad de los rationales, la falta de filtrado en el paso de rationalization y el aprendizaje desde ejemplos negativos. |
| [25:17](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=1517s) | **Detalle de STaR y resultados experimentales** | Setup con GPT-J en GSM8K, CommonsenseQA y aritmética, con resultados que muestran más eficiencia de datos pero poca ganancia en GSM8K. |
| [32:43](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=1963s) | **Conclusiones, variantes y debate sobre STaR** | Desafíos de evaluar rationales, comparación con distillation, y variantes como V-STaR y Quiet-STaR. |
| [37:34](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=2254s) | **Qué limita el desempeño de STaR** | Discusión grupal sobre cómo el techo lo marca la capacidad del modelo base para razonar y rationalizar. |
| [40:51](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=2451s) | **DeepSeekMath: datos y modelo base** | Se muestra cómo partir de un modelo de código y curar datos matemáticos de Common Crawl supera entrenar con arXiv. |
| [44:03](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=2643s) | **GRPO: RL sin critic** | Se presenta GRPO con baseline por grupo, advantage normalizado, y su comparación con PPO, rejection fine-tuning y STaR. |
| [47:43](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=2863s) | **Distribución de rewards, KL y majority@K** | Se discute por qué hace falta variedad de rewards, el rol del término KL y que GRPO mejora consistencia (majority@K) más que pass@K. |
| [53:22](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3202s) | **DAPO: estabilizar RL en problemas difíciles** | Se presentan asymmetric clipping y dynamic sampling para evitar entropy collapse y mantener señal en el gradiente. |
| [57:34](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3454s) | **Token-level loss, penalización de longitud y resultados** | Se explican el token-level loss y la penalización de respuestas truncadas, con la ablación que lleva de 30 a 50 en AIME. |
| [1:00:14](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3614s) | **Aprendizajes y comparación STaR, GRPO y DAPO** | Qué monitorear en RL (entropy, longitud, accuracy) y cuándo usar cada técnica, además de SFT versus RL. |
| [1:03:22](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3802s) | **Qué no mejoran estas técnicas y problemas abiertos** | No mejoran la capacidad fundamental ni el pass@K; se plantean verificadores, aprender de fallas y direcciones de investigación. |
| [1:08:00](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=4080s) | **Preguntas finales sobre RL y datos** | Proporción de RL frente a pre-training en modelos frontera, exploración dentro de lo que el modelo ya sabe y suficiencia de datos para verificar. |

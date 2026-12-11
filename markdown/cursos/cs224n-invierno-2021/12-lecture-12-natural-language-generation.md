# Lecture 12 - Natural Language Generation

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 12 de 23 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=1uMo8olr5ng)

## Resumen

Clase 12 del curso CS224N de Stanford (invierno 2021), dictada por Antoine Bosselut, sobre natural language generation con deep learning. Repasa cómo se entrena un modelo autorregresivo y compara estrategias de decodificación (greedy, beam search, sampling, top-k, top-p, temperature), junto con técnicas de entrenamiento como unlikelihood training y reinforcement learning. Cierra con métricas de evaluación automáticas y humanas, y con los riesgos éticos de los sistemas generativos.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Generación autorregresiva, Softmax sobre el vocabulario, Maximum likelihood y teacher forcing, Argmax y beam search, Repetición en decodificación greedy, Sampling con top-k y top-p (nucleus), Temperature scaling, kNN language models, Re-rankers, Unlikelihood training, Exposure bias, Reinforcement learning con recompensas, Métricas de overlap (BLEU) y BERTScore, Evaluación humana y sesgos en modelos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=1uMo8olr5ng&t=5s) | **Anuncios sobre assignment 5 y proyectos finales** | Se anuncia la nueva fecha de entrega del assignment 5 y se pide feedback sobre las propuestas de proyecto final. |
| [01:39](https://www.youtube.com/watch?v=1uMo8olr5ng&t=99s) | **Presentación del orador y definición de NLG** | Se presenta a Antoine Bosselut, se define natural language generation y se repasan sus aplicaciones como traducción, diálogo, resumen y generación creativa. |
| [09:07](https://www.youtube.com/watch?v=1uMo8olr5ng&t=547s) | **Repaso de generación autorregresiva y maximum likelihood** | Se recuerda cómo el modelo produce scores, softmax y tokens, y cómo se entrena minimizando la negative log likelihood con teacher forcing. |
| [12:47](https://www.youtube.com/watch?v=1uMo8olr5ng&t=767s) | **Decodificación con argmax y beam search** | Se explican los algoritmos de decodificación greedy, argmax y beam search, y sus límites en tareas abiertas. |
| [15:23](https://www.youtube.com/watch?v=1uMo8olr5ng&t=923s) | **Repetición en generación y mitigaciones** | Se analiza por qué los modelos caen en repeticiones, comparando RNN y transformers, y se revisan formas de reducirla. |
| [19:05](https://www.youtube.com/watch?v=1uMo8olr5ng&t=1145s) | **Sampling frente a decodificación determinística** | Se argumenta que el texto humano tiene más variabilidad que el greedy y se introduce el sampling junto con top-k y top-p (nucleus). |
| [24:49](https://www.youtube.com/watch?v=1uMo8olr5ng&t=1489s) | **Temperature scaling de las distribuciones** | Se explica cómo la temperatura aplana o afila la distribución de probabilidad sin cambiar el ranking de tokens. |
| [26:57](https://www.youtube.com/watch?v=1uMo8olr5ng&t=1617s) | **Rebalanceo en inferencia: kNN-LM y discriminadores** | Se presentan métodos que ajustan la distribución al decodificar usando una base de frases cercanas o gradientes de un clasificador externo. |
| [33:11](https://www.youtube.com/watch?v=1uMo8olr5ng&t=1991s) | **Re-rankers para mejorar las secuencias generadas** | Se explica cómo generar varias secuencias y reordenarlas con perplejidad o clasificadores de atributos, con sus riesgos. |
| [35:15](https://www.youtube.com/watch?v=1uMo8olr5ng&t=2115s) | **Cierre de decodificación y preguntas de la audiencia** | Se resumen los desafíos de decodificación y se responden preguntas sobre evaluar re-balanceos, modelar hablantes distintos y por qué el modelo sobrestima la cola larga. |
| [41:31](https://www.youtube.com/watch?v=1uMo8olr5ng&t=2491s) | **Diversidad y unlikelihood training** | Se discute que maximum likelihood favorece expresiones genéricas y se propone unlikelihood training para penalizar tokens repetidos. |
| [45:17](https://www.youtube.com/watch?v=1uMo8olr5ng&t=2717s) | **Exposure bias y alternativas de entrenamiento** | Se describe la diferencia entre contexto de entrenamiento y de generación, y se presentan sequence rewriting y enfoques semi-supervisados. |
| [48:02](https://www.youtube.com/watch?v=1uMo8olr5ng&t=2882s) | **Reinforcement learning para generación de texto** | Se plantea la generación como un MDP, con recompensas externas que escalan la pérdida de muestras, y se advierte sobre métricas usadas como recompensa. |
| [52:40](https://www.youtube.com/watch?v=1uMo8olr5ng&t=3160s) | **Inestabilidad de RL y cierre del entrenamiento** | Se explican el pre-entrenamiento con teacher forcing, las baselines de recompensa y el riesgo de explotar la función de recompensa. |
| [56:20](https://www.youtube.com/watch?v=1uMo8olr5ng&t=3380s) | **Evaluación y métricas de content overlap** | Se introduce la evaluación como paso previo al diseño y se analizan métricas de n-gramas como BLEU y sus límites en tareas abiertas. |
| [1:01:00](https://www.youtube.com/watch?v=1uMo8olr5ng&t=3660s) | **Métricas semánticas y basadas en embeddings** | Se presentan SPICE, word mover's distance, BERTScore, sentence mover's similarity y BLEURT como alternativas más correlacionadas con el juicio humano. |
| [1:04:06](https://www.youtube.com/watch?v=1uMo8olr5ng&t=3846s) | **Evaluación humana: criterios y limitaciones** | Se describen criterios como fluency, factuality y common sense, y las dificultades de estandarizar y ejecutar evaluaciones humanas. |
| [1:08:19](https://www.youtube.com/watch?v=1uMo8olr5ng&t=4099s) | **Conclusiones sobre evaluación en NLG** | Se resume que las métricas automáticas son un punto de partida, que los humanos siguen siendo clave y que el propio investigador debe revisar las salidas. |
| [1:09:53](https://www.youtube.com/watch?v=1uMo8olr5ng&t=4193s) | **Ética: toxicidad, sesgos y el caso Tay** | Se muestra cómo los modelos reproducen contenido tóxico de sus datos de entrenamiento, con el caso del chatbot Tay y ejemplos de sesgos en modelos preentrenados. |
| [1:14:38](https://www.youtube.com/watch?v=1uMo8olr5ng&t=4478s) | **Riesgos de desinformación y usos potencialmente dañinos** | Se analiza el riesgo de generadores de fake news y la necesidad de evaluar si una tecnología generativa justifica sus beneficios frente a sus daños. |
| [1:16:16](https://www.youtube.com/watch?v=1uMo8olr5ng&t=4576s) | **Limitaciones actuales y reflexiones finales del curso** | Se remarcan las limitaciones de los sistemas NLG y la dificultad de evaluarlos, y se invita a investigar en el área. |

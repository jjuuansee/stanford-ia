# SNLI, MultiNLI, and Adversarial NLI

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 34 de 63 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=NAMNv4M2j3g)

## Resumen

Primera parte de la unidad sobre natural language inference (NLI), centrada en tres datasets: SNLI, MultiNLI y Adversarial NLI. Se explica cómo se construyó cada uno con crowdsourcing, qué sesgos y limitaciones tienen, cómo evolucionó el rendimiento frente a la estimación de desempeño humano y por qué ANLI busca dificultar los modelos. Al final se mencionan otros datasets de NLI, incluidos los multilingües y de dominios específicos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Natural language inference (NLI), Entailment, neutral y contradiction, Premise y hypothesis, Crowdsourcing y sesgos de anotación, Acuerdo interanotador (Fleiss kappa), Estimación de desempeño humano, Cambio de género (mismatched condition), Anotaciones lingüísticas para error analysis, Coreferencia de eventos en contradicción, Adversarial NLI y ciclo humano-modelo, Dynabench, Benchmarks saturados y progreso superhumano en NLI

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NAMNv4M2j3g) | **Introducción a la serie sobre NLI** | Se presentan los tres datasets de la unidad y por qué son benchmarks útiles para entrenar sistemas diversos. |
| [00:34](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=34s) | **SNLI: origen, premisas y construcción de datos** | Se describe que las premisas son captions de Flickr30K, que las hipótesis fueron escritas por crowdworkers, los sesgos y estereotipos que aparecen, el tamaño del dataset y el acuerdo humano medido con Fleiss kappa. |
| [02:38](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=158s) | **Leaderboard de SNLI e interfaz de crowdsourcing** | Se muestra cómo los ensembles de deep learning dominan el leaderboard y cómo era la interfaz donde los crowdworkers generaban una hipótesis por etiqueta. |
| [03:41](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=221s) | **Ejemplos con incertidumbre y contradicción por coreferencia** | Se analizan casos ambiguos y se explica por qué pares como barcos hundidos en distintos océanos se etiquetan como contradicción, asumiendo coreferencia del evento. |
| [05:15](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=315s) | **Progreso en SNLI y superación del desempeño humano** | Se muestra la curva del leaderboard de SNLI, que pasó del paper original al superhumano en 2019 dentro de la métrica restringida usada. |
| [05:46](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=346s) | **MultiNLI: géneros de entrenamiento y condición mismatched** | Se explica que MultiNLI usa cinco géneros para entrenar y otros distintos en dev y test, lo que obliga a generalizar a dominios nuevos. |
| [07:20](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=440s) | **MultiNLI: validación y anotaciones lingüísticas** | Se resume el proceso de validación con alto acuerdo y las anotaciones de fenómenos como voz activa/pasiva, negación, cuantificadores o modalidad, útiles para error analysis. |
| [08:22](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=502s) | **Leaderboard de MultiNLI en Kaggle** | Se compara el progreso en Kaggle, más variable que SNLI, y se advierte que superar al humano en esta métrica no implica razonamiento de sentido común. |
| [09:25](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=565s) | **ANLI: motivación adversarial y fuentes diversas** | Se plantea que los buenos resultados en SNLI y MultiNLI pueden deberse a artefactos del dataset, y se presenta ANLI con premisas de fuentes variadas. |
| [10:27](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=627s) | **Ciclo de recolección humano-modelo en ANLI** | El anotador escribe una hipótesis para una etiqueta objetivo, el modelo predice, y si no se engaña se reintenta; si se engaña, el par se valida de forma independiente. |
| [11:31](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=691s) | **Rondas de ANLI y splits de train, dev y test** | Se explican las tres rondas con modelos cada vez más entrenados, la inclusión de ejemplos correctos e incorrectos en train y que dev y test contienen solo ejemplos que engañaron al modelo. |
| [12:34](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=754s) | **Dynabench y benchmarks adversariales** | Se presenta Dynabench como proyecto open source para crear datasets adversariales en varios dominios, con el ejemplo de Dynasent. |
| [13:06](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=786s) | **Otros datasets de NLI: GLUE, SuperGLUE y FEVER** | Se mencionan benchmarks que incluyen tareas de NLI y FEVER como verificación de hechos traducida a formato NLI. |
| [13:36](https://www.youtube.com/watch?v=NAMNv4M2j3g&t=816s) | **Datasets multilingües y de dominios especializados** | Se describen corpus en chino y turco, XNLI con traducciones para más de una docena de idiomas, y datasets de medicina y ciencia para evaluar dominios técnicos. |

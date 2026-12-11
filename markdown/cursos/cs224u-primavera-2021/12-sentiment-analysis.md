# Sentiment Analysis

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 12 de 63 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=sRw3Dtjhlk0)

## Resumen

Es la primera clase de una serie sobre análisis de sentimiento supervisado en el curso de Stanford CS224U. Presenta el problema, sus dificultades lingüísticas (ironía, lenguaje no literal, sentimiento frente a hechos) y su relevancia industrial, y anticipa los datasets SST-3 y DynaSent y el plan de trabajo de la unidad.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** análisis de sentimiento, clasificación ternaria (positivo, negativo, neutral), sentimiento vs. hechos objetivos, perspectiva del hablante, lenguaje no literal (ironía, sarcasmo), dependencia del contexto, Stanford Sentiment Treebank (SST-3), DynaSent, sst.py, bake-off, affective computing, transferencia entre dominios

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sRw3Dtjhlk0) | **Presentación de la unidad de análisis de sentimiento** | Se introduce la serie de screencasts sobre sentiment analysis supervisado y se plantea que es un problema profundo e importante para NLU, tanto científica como industrialmente. |
| [00:38](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=38s) | **Plan general de la unidad y objetivos** | Se describe la secuencia de screencasts: consejos prácticos, datasets SST y DynaSent, el código sst.py, metodología (tuning de hiperparámetros y comparación de clasificadores) y representaciones de features. |
| [02:15](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=135s) | **Materiales, notebooks, tarea y lecturas recomendadas** | Se enumeran el código, los notebooks sobre SST, features construidas a mano y redes neuronales, la tarea del bake-off y las lecturas obligatorias y complementarias (Pang y Lee, Goldberg 2015). |
| [03:17](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=197s) | **Ejemplos ambiguos: sentimiento frente a hechos** | A partir de frases como el terremoto en California o el equipo que perdió, se discute cuándo una oración expresa sentimiento y cómo importa la perspectiva del hablante. |
| [05:21](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=321s) | **Lenguaje no literal y dependencia del contexto** | Se analizan casos de ironía, sarcasmo, insultos amistosos y reseñas mixtas como la de 2001, que muestran la dificultad lingüística real del problema. |
| [06:54](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=414s) | **Sentiment analysis en la industria y sus límites** | Se señala que las herramientas comerciales siguen quedándose cortas, citando un artículo de 2013 que cuestiona la precisión de alrededor del 70 % y titulares sobre affective computing. |
| [08:28](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=508s) | **De la clasificación a la toma de decisiones** | Se argumenta que los gráficos de positivo y negativo no alcanzan para decidir, y que hace falta entender por qué cambia el sentimiento y qué dicen los clientes. |
| [09:32](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=572s) | **Affective computing y espacio emocional de alta dimensión** | Se presenta un diagrama de emociones y estados de ánimo con transiciones sistemáticas, y se propone ir más allá de la polaridad simple hacia dimensiones emocionales más ricas. |
| [10:34](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=634s) | **Tareas adyacentes al análisis de sentimiento** | Se enumeran problemas como subjetividad, sesgo, sarcasmo, discurso de odio, trolls, polarización y cortesía, con papers y datasets públicos sugeridos para proyectos. |
| [11:05](https://www.youtube.com/watch?v=sRw3Dtjhlk0&t=665s) | **Datasets principales SST-3 y DynaSent para el bake-off** | Se describen SST-3 (reseñas de películas) y DynaSent (reseñas de productos y servicios, sobre todo restaurantes de Yelp), que comparten formulación ternaria y servirán para el nuevo split de dev/test y para estudiar transferencia entre dominios. |

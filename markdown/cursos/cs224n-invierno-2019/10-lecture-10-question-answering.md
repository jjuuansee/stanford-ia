# Lecture 10 – Question Answering

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 10 de 22 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=yIdF-17HwSk)

## Resumen

La clase trata sobre question answering sobre texto, una de las aplicaciones de deep learning en NLP con mayor uso comercial. Recorre la historia del área (desde los sistemas clásicos y TREC hasta SQuAD), las métricas de evaluación y la evolución de las arquitecturas, con foco en el Stanford Attentive Reader, BiDAF y FusionNet, y cierra con la llegada de BERT y los modelos de contextual embeddings.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md)

**Conceptos:** Reading comprehension, Open-domain question answering, Extractive QA (span), SQuAD 1.1 y 2.0, Exact match y F1, Stanford Attentive Reader, Atención bilineal, BiDAF y attention flow, FusionNet, Contextual embeddings (ELMo, BERT)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yIdF-17HwSk) | **Presentación del tema y plan de la clase** | Se anuncia que la clase va a tratar question answering sobre texto y se describe la estructura: motivación, historia, SQuAD y modelos. |
| [00:36](https://www.youtube.com/watch?v=yIdF-17HwSk&t=36s) | **Recordatorios sobre el proyecto final** | Se repasan la encuesta de mitad de cuarter, el mecanismo de propuesta de proyecto, los materiales del proyecto default y la importancia del informe final. |
| [06:30](https://www.youtube.com/watch?v=yIdF-17HwSk&t=390s) | **Motivación del question answering y casos reales** | Se muestran ejemplos de preguntas en buscadores y se explica por qué la recuperación de documentos completos no alcanza para dar respuestas directas. |
| [10:16](https://www.youtube.com/watch?v=yIdF-17HwSk&t=616s) | **Reading comprehension: definición e historia temprana** | Se describe la tarea de reading comprehension, sus antecedentes en los 70 (Yale, Shank) y la propuesta de Burges de machine comprehension con el corpus MCTest. |
| [14:38](https://www.youtube.com/watch?v=yIdF-17HwSk&t=878s) | **Cambio a deep learning y nacimiento de datasets grandes** | Se explica por qué el aprendizaje supervisado necesita datasets grandes y se mencionan CNN/Daily Mail y SQuAD como hitos que impulsaron el área. |
| [16:13](https://www.youtube.com/watch?v=yIdF-17HwSk&t=973s) | **Historia del open-domain QA: TREC y DeepQA** | Se repasan los primeros sistemas de QA sobre enciclopedias, la competencia TREC de 1999 y el sistema DeepQA de IBM que compitió en Jeopardy. |
| [20:02](https://www.youtube.com/watch?v=yIdF-17HwSk&t=1202s) | **Sistemas clásicos complejos y factoid QA** | Se describe la arquitectura multietapa de los sistemas tradicionales (parsing, clasificación del tipo de pregunta, NER, prueba lógica) y el caso de las preguntas factoid. |
| [24:47](https://www.youtube.com/watch?v=yIdF-17HwSk&t=1487s) | **Formato de SQuAD y respuestas como spans** | Se presenta SQuAD con un ejemplo de Super Bowl 50 y se explica que la respuesta siempre es una subsecuencia de palabras del pasaje. |
| [27:59](https://www.youtube.com/watch?v=yIdF-17HwSk&t=1679s) | **Métricas de evaluación: exact match y F1** | Se explican el exact match, el F1 a nivel de palabras con precisión y recall, y la razón por la que el F1 es la métrica principal. |
| [31:07](https://www.youtube.com/watch?v=yIdF-17HwSk&t=1867s) | **Leaderboard de SQuAD 1.1 y evolución de los modelos** | Se comparan la baseline de regresión logística, los primeros modelos neuronales, BiDAF y los ensembles, y se discute que el rendimiento humano tiene matices en su medición. |
| [36:25](https://www.youtube.com/watch?v=yIdF-17HwSk&t=2185s) | **SQuAD 2.0: preguntas sin respuesta** | Se introduce la versión 2.0, donde la mitad de las preguntas no tiene respuesta en el pasaje, y se describe el scoring con un token especial de no answer. |
| [40:43](https://www.youtube.com/watch?v=yIdF-17HwSk&t=2443s) | **Limitaciones de SQuAD y errores de comprensión** | Se muestran errores de los modelos en preguntas sin respuesta y se discuten los límites del formato span, el solapamiento léxico y la aplicación práctica en industria. |
| [48:46](https://www.youtube.com/watch?v=yIdF-17HwSk&t=2926s) | **Stanford Attentive Reader: arquitectura base** | Se describe el modelo con encoders bi-LSTM para pregunta y pasaje, atención bilineal sobre el pasaje y predicción independiente de inicio y fin del span. |
| [55:08](https://www.youtube.com/watch?v=yIdF-17HwSk&t=3308s) | **Importancia de los hiperparámetros en modelos simples** | Se argumenta que un modelo simple bien optimizado puede superar a modelos más complejos y se compara el Attentive Reader con los sistemas de la época. |
| [57:13](https://www.youtube.com/watch?v=yIdF-17HwSk&t=3433s) | **Stanford Attentive Reader++: mejoras** | Se presentan las mejoras: uso de todos los estados del LSTM, un sentinel vector, LSTM profundo, features NER, POS, frecuencia de palabra y features de matching. |
| [1:03:41](https://www.youtube.com/watch?v=yIdF-17HwSk&t=3821s) | **Resultados y análisis de error de Reader++** | Se muestra la ganancia de rendimiento frente a la baseline tradicional y se explica que la mayor parte de la mejora viene de un mejor matching semántico entre pregunta y pasaje. |
| [1:05:51](https://www.youtube.com/watch?v=yIdF-17HwSk&t=3951s) | **Preguntas sobre atención y arquitectura BiDAF** | Se responde una pregunta sobre atención con redes no lineales y luego se presenta BiDAF con sus capas de embeddings, LSTM y bidirectional attention flow. |
| [1:15:19](https://www.youtube.com/watch?v=yIdF-17HwSk&t=4519s) | **FusionNet: variantes de atención y costo computacional** | Se describen las distintas formas de atención (bilineal, factorizada, ReLU) y el diseño de FusionNet, que combina varios tipos de atención en capas profundas. |
| [1:19:32](https://www.youtube.com/watch?v=yIdF-17HwSk&t=4772s) | **Contextual embeddings: ELMo, BERT y el leaderboard actual** | Se introducen los embeddings contextuales entrenados con language modeling y se señala que los mejores sistemas de SQuAD 2.0 usan BERT como submódulo. |

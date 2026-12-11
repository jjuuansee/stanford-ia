# Lecture 20 – Future of NLP + Deep Learning

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 20 de 22 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=3wWZBGN-iX8)

## Resumen

Kevin Clark, estudiante de doctorado de Stanford, da la última clase del curso sobre el futuro de NLP y deep learning. Se centra en aprovechar datos no etiquetados para traducción automática, incluida la traducción no supervisada, y en el escalado de modelos como GPT-2. También analiza el impacto social de estos modelos, los nuevos datasets y líneas de investigación como interpretabilidad y few-shot learning.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** pre-entrenamiento con language modeling, back-translation, self-training, cross-lingual embeddings, traducción no supervisada, denoising autoencoder, escalado de modelos y datos, GPT-2 y zero-shot learning, multilingual BERT y XLM, few-shot learning, probing de representaciones, sesgo en sistemas de alto impacto

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3wWZBGN-iX8) | **Presentación del tema y agenda de la charla** | Kevin Clark presenta la última clase, explica la dificultad de predecir el futuro del campo y anuncia los temas: datos no etiquetados, escalado, impacto social e investigación futura. |
| [03:19](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=199s) | **Por qué el deep learning funciona: escalado** | Explica que el éxito reciente del deep learning se debe a su capacidad de escalar con datos y tamaño de modelo, no a una mayor sofisticación teórica, y muestra casos como ImageNet, traducción y juegos. |
| [06:27](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=387s) | **Escasez de datos etiquetados en NLP** | Muestra que los datasets de NLP son pequeños y dominados por inglés, mientras que el texto sin etiquetar es fácil de conseguir, lo que motiva usar datos no etiquetados. |
| [08:03](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=483s) | **Pre-entrenamiento de traducción con language modeling** | Describe inicializar encoder y decoder de un sistema de traducción con language models preentrenados en cada idioma, con mejoras de unos dos puntos BLEU. |
| [12:14](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=734s) | **Self-training y back-translation** | Presenta self-training, que resulta circular, y luego back-translation, que usa un modelo en la dirección inversa para generar pares sintéticos y mejora la traducción con datos monolingües. |
| [19:47](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=1187s) | **Traducción no supervisada palabra a palabra** | Explica cómo alinear embeddings de dos idiomas mediante una matriz ortogonal entrrenada con entrenamiento adversarial, de modo que un discriminador no distinga el idioma de origen. |
| [26:11](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=1571s) | **Traducción no supervisada de oraciones con seq2seq** | Describe un seq2seq con encoder y decoder compartidos, entrenado con denoising autoencoder y back-translation, y explica por qué la representación del encoder tiende a ser independiente del idioma. |
| [34:03](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=2043s) | **Resultados y límites de la traducción no supervisada** | Compara con sistemas supervisados, muestra que con pocos datos rinde igual o mejor, aplica attribute transfer entre tonos de tweets y señala que el rendimiento cae en idiomas poco emparentados como turco. |
| [38:17](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=2297s) | **BERT multilingüe y cross-lingual BERT** | Muestra el multilingual BERT de Google y la extensión de Facebook que combina masked LM con traducción, lo que mejora la traducción no supervisada en unos 10 puntos BLEU. |
| [40:59](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=2459s) | **GPT-2 y el escalado de modelos** | Compara tamaños de modelos de ELMo a GPT-2 con 1.500 millones de parámetros, muestra la tendencia exponencial de cómputo y explica el paralelismo de datos y de modelos. |
| [46:45](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=2805s) | **GPT-2: corpus web, zero-shot y conocimiento del mundo** | Describe el corpus filtrado con Reddit, las tareas zero-shot mediante prompts y los resultados en lectura, resumen, traducción y preguntas, incluyendo conocimiento de hechos del mundo. |
| [55:11](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=3311s) | **Debate sobre liberar el modelo GPT-2** | Expone la decisión de OpenAI de no liberar el modelo completo por riesgos de desinformación, los argumentos a favor y en contra, y la reacción de la comunidad. |
| [58:22](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=3502s) | **Sesgos y riesgos en aplicaciones de alto impacto** | Analiza el uso de NLP en justicia, contratación, corrección de exámenes y chatbots, con ejemplos de sesgo como el caso de Amazon y el chatbot de Microsoft, y propone un enfoque interdisciplinario. |
| [1:03:33](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=3813s) | **BERT, GLUE y el fin de la ingeniería de arquitecturas** | Muestra que BERT mejora mucho más en GLUE y SQuAD que las innovaciones arquitectónicas, lo que sugiere que escalar datos y modelos da más beneficio que diseñar arquitecturas nuevas. |
| [1:06:13](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=3973s) | **Datasets más difíciles: QuAC y HotPotQA** | Presenta nuevos benchmarks que requieren contexto de diálogo o razonamiento multi-salto, y explica por qué construir preguntas sin ver el pasaje produce tareas más realistas. |
| [1:09:54](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=4194s) | **Multitarea, bajos recursos y few-shot learning** | Argumenta que el entrenamiento multitarea mejora a BERT en GLUE y que hay que atender idiomas con pocos datos y modelos livianos, y plantea el desafío de aprender de cinco o diez ejemplos como lo hacen los humanos. |
| [1:13:06](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=4386s) | **Interpretabilidad y probing de modelos** | Distingue explicar predicciones individuales de entender qué aprende el modelo, y muestra con diagnostic classifiers que las capas de BERT codifican distintos niveles lingüísticos. |
| [1:16:50](https://www.youtube.com/watch?v=3wWZBGN-iX8&t=4610s) | **NLP en industria, biomedicina y conclusiones** | Repasa aplicaciones en diálogo, atención al cliente y lectura automática de la literatura biomédica, y cierra destacando el progreso de los últimos cinco años y la importancia del impacto social. |

# Lecture 11 - Benchmarking by Yann Dubois

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 12 de 23 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=TO0CqzqiArM)

## Resumen

Yann Dubois explica por qué y cómo medir el rendimiento de modelos de lenguaje en cada etapa del desarrollo, desde las tareas cerradas clásicas hasta la evaluación de LLMs. Repasa métricas de overlap y basadas en embeddings, la evaluación humana y con LLMs como jueces (Chatbot Arena, AlpacaEval), y cierra con los problemas actuales: inconsistencias de formato, contaminación de datos, monocultura en inglés y sesgos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Accuracy, precision, recall y F1, Spurious correlations en benchmarks, BLEU y ROUGE, BERTScore y BLEURT, Evaluación humana y acuerdo entre anotadores, LLM-as-judge (GPT-4 como evaluador), Chatbot Arena y ranking Elo, AlpacaEval y sesgo de longitud, Perplexity como métrica de pretraining, Contaminación de test sets, MMLU y sus implementaciones inconsistentes, Reproducibilidad de benchmarks

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=TO0CqzqiArM) | **Por qué medir performance y rol de los benchmarks académicos** | Distingue las necesidades de evaluación según la etapa (entrenamiento, desarrollo, selección y deploy) y explica por qué los benchmarks académicos buscan reproducibilidad, con MMLU como ejemplo. |
| [07:54](https://www.youtube.com/watch?v=TO0CqzqiArM&t=474s) | **Tareas close-ended, SuperGLUE y métricas de clasificación** | Repasa tareas con respuesta acotada (sentiment, NLI, POS, NER, coreference, QA), el benchmark SuperGLUE y por qué accuracy engaña con clases desbalanceadas como en spam. |
| [15:46](https://www.youtube.com/watch?v=TO0CqzqiArM&t=946s) | **Spurious correlations y origen de las etiquetas** | Muestra con SNLI que los modelos aciertan mirando solo la hipótesis, porque los humanos solían usar negaciones al escribirla, lo que infla el rendimiento. |
| [17:52](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1072s) | **Tareas open-ended: summarization, traducción e instruction-following** | Presenta tareas sin respuesta única y con distintos niveles de calidad, y el instruction-following como tarea general que engloba a todas las demás. |
| [20:25](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1225s) | **Métricas de overlap léxico: BLEU y ROUGE** | Explica cómo comparan n-gramas entre la generación y la referencia, con BLEU enfocado en precisión y ROUGE en recall, y sus fallas semánticas con ejemplos como 'Yup' o 'Heck no'. |
| [25:13](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1513s) | **Métricas con embeddings: BERTScore y BLEURT** | Muestra cómo usar embeddings y BERT para comparar semánticamente generaciones y referencias, y cómo BLEURT hace fine-tuning de BERT para predecir juicios humanos. |
| [29:33](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1773s) | **Referencias pobres y evaluación reference-free con GPT-4** | Señala que las métricas correlacionan mal con humanos por referencias de baja calidad y presenta la evaluación sin referencia usando GPT-4, con benchmarks como AlpacaEval y MT-Bench. |
| [33:13](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1993s) | **Evaluación humana: problemas de costo y acuerdo** | Describe por qué los humanos son el estándar pero son lentos, caros y tienen bajo acuerdo entre anotadores, además de problemas de reproducibilidad, incentivos desalineados y selección de anotadores. |
| [43:41](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2621s) | **Chatbot Arena y LLMs como jueces** | Presenta el ranking por Elo de Chatbot Arena y cómo GPT-4 como evaluador es mucho más barato y tiene mayor acuerdo con los humanos por su baja varianza, pero con sesgos de longitud, listas y posición. |
| [50:30](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3030s) | **AlpacaEval: funcionamiento, correlación y reponderación** | Explica cómo AlpacaEval calcula un win rate con GPT-4, reponderando por longitud para corregir el sesgo hacia respuestas largas, y muestra que el self-bias existe pero es menor de lo esperado. |
| [54:47](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3287s) | **Benchmarks actuales de LLMs, agentes y perplexity** | Repasa HELM, Open LLM Leaderboard, MMLU y coding con tests, la evaluación de agentes en sandboxes y la alta correlación de la perplexity con el rendimiento downstream. |
| [1:03:52](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3832s) | **Inconsistencia de formato y tres implementaciones de MMLU** | Muestra que cambiar símbolos, prompts o el método de decodificación altera los rankings, y que tres implementaciones de MMLU daban resultados muy distintos (63.6 frente a 48.8). |
| [1:07:06](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4026s) | **Contaminación y overfitting en test sets** | Explica cómo los resultados en Codeforces y GSM8K sugieren contaminación del pretraining, y propone test sets privados y dinámicos, además de detectar contaminación por probabilidades o por el orden de los ejemplos. |
| [1:11:21](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4281s) | **Monocultura en inglés y métricas que promedian todo** | Señala que la mayoría de los papers de ACL solo evalúan en inglés y con accuracy, y que promediar ejemplos ignora su peso real, la eficiencia y los sesgos. |
| [1:15:32](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4532s) | **Sesgos de evaluadores LLM e incentivos académicos** | Analiza qué opiniones reflejan los LLMs tras el fine-tuning y por qué los incentivos académicos y los revisores mantienen métricas como BLEU aunque se sepa que son malas. |
| [1:18:39](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4719s) | **Conclusiones y preguntas sobre sesgos y rúbricas** | Resume los tipos de evaluación y sus desafíos, recomienda revisar los outputs a mano y discute cómo usar rúbricas detalladas con LLMs como evaluadores para reducir sesgos. |

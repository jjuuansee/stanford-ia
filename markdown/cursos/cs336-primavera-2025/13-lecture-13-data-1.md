# Lecture 13: Data 1

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 13 de 17 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=WePxmeXU1xg)

## Resumen

Primera clase de datos del curso CS336: repasa de dónde sale la data de preentrenamiento de los LLMs, desde BERT y WebText hasta Common Crawl, C4, The Pile, FineWeb, DCLM y Nemotron-CC, con sus filtros de calidad y deduplicación. Después trata copyright y fair use, y cierra con mid-training y post-training (long context, instruction data y datos sintéticos).

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Common Crawl, filtrado por calidad, deduplicación, fastText classifier, DCLM-baseline, Nemotron-CC, copyright y fair use, data poisoning, mid-training, long context extension, instruction data sintética, HTML a texto (WARC vs WET)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WePxmeXU1xg) | **Por qué los datos son lo más importante** | Se argumenta que los datos son el factor clave y que las empresas casi no los revelan, a diferencia de la arquitectura. |
| [02:44](https://www.youtube.com/watch?v=WePxmeXU1xg&t=164s) | **Etapas de entrenamiento y ejemplo de OLMo** | Se distinguen pre-training, mid-training y post-training, con los data mixes de AI2 como ejemplo concreto. |
| [06:24](https://www.youtube.com/watch?v=WePxmeXU1xg&t=384s) | **BERT: BooksCorpus y Wikipedia** | Se analiza qué hay realmente en BooksCorpus y en Wikipedia, y se muestra el riesgo de data poisoning en los dumps. |
| [12:15](https://www.youtube.com/watch?v=WePxmeXU1xg&t=735s) | **GPT-2 WebText y Common Crawl** | WebText usa links de Reddit con karma como filtro de calidad, y se explica cómo funciona el crawling de Common Crawl y los formatos WARC y WET. |
| [18:08](https://www.youtube.com/watch?v=WePxmeXU1xg&t=1088s) | **Preguntas: robots.txt, filtrado y medios** | Se responden dudas sobre filtrado de contenido ofensivo, robots.txt, crawlers propios de los laboratorios e imágenes. |
| [21:23](https://www.youtube.com/watch?v=WePxmeXU1xg&t=1283s) | **CCNet y C4: filtrado de Common Crawl** | Se compara el filtrado basado en modelo (n-gram sobre Wikipedia) con el filtrado por reglas heurísticas de C4. |
| [27:45](https://www.youtube.com/watch?v=WePxmeXU1xg&t=1665s) | **GPT-3 y The Pile** | Se describe el clasificador de calidad de GPT-3 y la composición de The Pile, con fuentes como PubMed, arXiv, Enron y Gutenberg. |
| [32:43](https://www.youtube.com/watch?v=WePxmeXU1xg&t=1963s) | **Libros, shadow libraries y ventaja de datos** | Se discute si plataformas como X o Google tienen ventaja por sus datos, y el caso de Books3 y LibGen. |
| [36:30](https://www.youtube.com/watch?v=WePxmeXU1xg&t=2190s) | **Stack Exchange y GitHub** | Se muestra cómo el contenido tipo QA de Stack Exchange borra la línea con post-training y cómo se procesa GitHub (The Stack). |
| [41:45](https://www.youtube.com/watch?v=WePxmeXU1xg&t=2505s) | **MassiveText, Llama y RedPajama** | Se repasan los datasets de Gopher y Llama, con filtros por reglas, y sus reproducciones abiertas. |
| [46:34](https://www.youtube.com/watch?v=WePxmeXU1xg&t=2794s) | **RefinedWeb, FineWeb y Dolma** | Datasets centrados en la web con reglas y deduplicación, sin filtrado basado en modelos. |
| [50:54](https://www.youtube.com/watch?v=WePxmeXU1xg&t=3054s) | **DCLM: filtrado con clasificador fastText** | Se explica cómo DCLM reduce 240T tokens a 3.8T con un clasificador entrenado con datos tipo instrucción y ELI5. |
| [55:16](https://www.youtube.com/watch?v=WePxmeXU1xg&t=3316s) | **Nemotron-CC: más tokens con calidad** | Combina clasificadores, ensemble por buckets y reescritura con LLMs para obtener 6.3T tokens. |
| [1:00:28](https://www.youtube.com/watch?v=WePxmeXU1xg&t=3628s) | **Copyright, licencias y fair use** | Se explica la ley de copyright, licencias y Creative Commons, los criterios de fair use y cómo aplican al entrenamiento. |
| [1:10:02](https://www.youtube.com/watch?v=WePxmeXU1xg&t=4202s) | **Mid-training y long context** | El contexto largo se agrega tarde en el entrenamiento usando libros y datos sintéticos con dependencias de largo alcance. |
| [1:12:13](https://www.youtube.com/watch?v=WePxmeXU1xg&t=4333s) | **Datos de instrucciones y post-training** | De Flan y Super-NaturalInstructions a Alpaca, Vicuna, Llama 2 y Llama-Nemotron, con datos sintéticos y anotadores. |
| [1:17:11](https://www.youtube.com/watch?v=WePxmeXU1xg&t=4631s) | **Conclusiones** | Los datos no caen del cielo: requieren procesamiento heurístico y son lo que diferencia a los modelos, con cuestiones legales y éticas abiertas. |

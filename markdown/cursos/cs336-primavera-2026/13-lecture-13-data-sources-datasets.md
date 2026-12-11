# Lecture 13: Data (Sources, Datasets)

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 13 de 18 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=-qm0ln33G24)

## Resumen

Clase de CS336 sobre de dónde sale la data para entrenar language models: qué se puede crawlear en la web, el marco legal de copyright y fair use, y un recorrido histórico por los datasets de pre-training (BERT, GPT-2/3, C4, The Pile, Llama, FineWeb, DCLM, Nemotron). Cierra con datasets de código (The Stack) y Common Pile, un corpus solo con licencias permisivas.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Common Crawl, robots.txt, copyright y fair use, shadow libraries, quality filtering, fastText classifier, deduplicación, datos sintéticos, The Pile, FineWeb, DCLM, The Stack, Common Pile

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-qm0ln33G24) | **Por qué la data es lo más importante** | Se argumenta que los datos son el diferencial de los modelos, por qué las empresas no los revelan y cómo se reparten entre pre-training, mid-training y post-training. |
| [04:14](https://www.youtube.com/watch?v=-qm0ln33G24&t=254s) | **El mito de entrenar con todo internet** | La web son servidores vivos y un crawler solo alcanza una parte: contenido dinámico, deep web y sitios con autenticación quedan afuera. |
| [07:21](https://www.youtube.com/watch?v=-qm0ln33G24&t=441s) | **Restricciones técnicas y legales del crawling** | Robots.txt, Cloudflare y términos de servicio, con evidencia de que las restricciones crecieron mucho desde 2023, más problemas de carga de servidores y shadow libraries. |
| [14:16](https://www.youtube.com/watch?v=-qm0ln33G24&t=856s) | **Copyright, licencias y fair use** | Se explican los fundamentos del copyright, las licencias como Creative Commons y los cuatro factores de fair use aplicados a language models. |
| [27:35](https://www.youtube.com/watch?v=-qm0ln33G24&t=1655s) | **Casos judiciales: NYT, Anthropic y Meta** | Repaso de los litigios recientes: entrenar se consideró fair use en los fallos, pero piratear libros sigue siendo ilegal, con el acuerdo de 1.5 mil millones de Anthropic. |
| [30:43](https://www.youtube.com/watch?v=-qm0ln33G24&t=1843s) | **Preguntas sobre licencias cambiantes** | Qué pasa cuando una licencia cambia con el tiempo y cómo afecta al contenido nuevo de plataformas como Reddit. |
| [32:17](https://www.youtube.com/watch?v=-qm0ln33G24&t=1937s) | **Common Crawl y cómo funciona un crawler** | Qué es Common Crawl, su escala, los formatos WARC y WET, la conversión de HTML a texto y los desafíos de duplicación al crawlear. |
| [36:01](https://www.youtube.com/watch?v=-qm0ln33G24&t=2161s) | **Fuentes de alta calidad: Wikipedia, GitHub, arXiv** | Cómo se obtienen y licencian estas fuentes mediante dumps, incluyendo el ataque de poisoning a Wikipedia justo antes del dump. |
| [43:26](https://www.youtube.com/watch?v=-qm0ln33G24&t=2606s) | **Preguntas: datos sintéticos y libros pirateados** | Respuestas sobre el uso de datos generados por modelos y la imposibilidad de evitar sitios con libros pirateados en un crawl general. |
| [45:00](https://www.youtube.com/watch?v=-qm0ln33G24&t=2700s) | **Primeros datasets: BERT, GPT-2, CCNet y C4** | Evolución de Books Corpus, WebText basado en links de Reddit, filtrado con language model estilo Wikipedia y reglas manuales de C4. |
| [52:30](https://www.youtube.com/watch?v=-qm0ln33G24&t=3150s) | **GPT-3 y The Pile** | GPT-3 usa un quality classifier sobre Common Crawl; The Pile reúne fuentes diversas como Books3, arXiv, Stack Exchange y Enron Emails. |
| [57:54](https://www.youtube.com/watch?v=-qm0ln33G24&t=3474s) | **Gopher y Llama 1** | MassiveWeb con reglas manuales y Llama 1 con su mezcla de fuentes, incluyendo el problema que generó Books3. |
| [1:02:07](https://www.youtube.com/watch?v=-qm0ln33G24&t=3727s) | **RefinedWeb, FineWeb y Dolma** | Datasets basados solo en la web con filtrado por reglas, deduplicación y remoción de PII, que escalan a 15 billones de tokens. |
| [1:04:51](https://www.youtube.com/watch?v=-qm0ln33G24&t=3891s) | **DCLM y Nemotron: filtrado basado en modelos** | Clasificadores fastText para quality filtering y el uso de rephrasing y datos sintéticos de Nemotron para recuperar más tokens. |
| [1:11:09](https://www.youtube.com/watch?v=-qm0ln33G24&t=4269s) | **The Stack: datasets de código** | Licencias permisivas, metadata de GitHub, linearización de pull requests y traducción a LLVM para lenguajes de pocos recursos. |
| [1:14:55](https://www.youtube.com/watch?v=-qm0ln33G24&t=4495s) | **Common Pile: solo licencias permisivas** | Intento de entrenar con 8 TB de datos permisivos, las dificultades de license laundering y comparación con otros modelos. |
| [1:19:19](https://www.youtube.com/watch?v=-qm0ln33G24&t=4759s) | **Cierre y conclusiones** | La data tiene origen técnico y social, el filtrado es clave y el procesamiento sigue basado en intuición, con espacio para investigación. |

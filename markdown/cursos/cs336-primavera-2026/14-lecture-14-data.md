# Lecture 14: Data

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 14 de 18 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=5sxHosTLPF8)

## Resumen

Segunda clase sobre datos para entrenar LLMs. Recorre el pipeline de pre-training (transformación de HTML/PDF a texto, filtrado con clasificadores, deduplicación con MinHash y LSH, y mezcla de fuentes con métodos basados en regresión) y cierra con datos de post-training sintéticos para código y agentes de software.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** HTML a texto, FinePDFs y OCR con VLM, filtrado de calidad con fastText, KenLM, deduplicación exacta y aproximada, Jaccard similarity, MinHash, locality-sensitive hashing (bandas y filas), data mixing, UniMax y cap de epochs, RegMix / Olmix, simulated epoching, datos sintéticos de post-training, SWE-Zero

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5sxHosTLPF8) | **Repaso y plan de la clase** | Se recapitula la clase anterior (origen legal y técnico de los datos) y se presenta el pipeline: transformación, filtrado, deduplicación, mezcla y post-training. |
| [01:06](https://www.youtube.com/watch?v=5sxHosTLPF8&t=66s) | **Transformación de HTML a texto** | Se explica que la extracción de contenido es heurística, basada en reglas y con pérdida, con problemas como tablas anidadas y qué cuenta como contenido. |
| [04:20](https://www.youtube.com/watch?v=5sxHosTLPF8&t=260s) | **PDFs y FinePDFs** | Se cubren los desafíos de los PDFs (truncados, escaneados, falta de estructura semántica), la conversión con OCR vía VLM y su mayor calidad promedio. |
| [06:56](https://www.youtube.com/watch?v=5sxHosTLPF8&t=416s) | **Marco general de filtrado** | Se plantea el esquema de datos target chicos y datos raw grandes para elegir un subconjunto similar, con usos como idioma, calidad y toxicidad. |
| [09:02](https://www.youtube.com/watch?v=5sxHosTLPF8&t=542s) | **Clasificadores: KenLM y fastText** | Se comparan modelos generativos baratos (n-gramas) contra clasificadores lineales con umbral, y se explica por qué hoy casi todos usan filtrado basado en modelos. |
| [11:42](https://www.youtube.com/watch?v=5sxHosTLPF8&t=702s) | **Ejemplos: idioma, matemática, GPT-3 y phi-1** | Se muestran instancias del filtrado: identificación de idioma, OpenMathText, GPT-3, LLaMA, phi-1 con GPT-4 como clasificador y toxicidad con Jigsaw. |
| [17:30](https://www.youtube.com/watch?v=5sxHosTLPF8&t=1050s) | **Calidad óptima según tokens de entrenamiento** | Se muestra con un experimento que el umbral de calidad depende de cuántos tokens se entrena: con más epochs, los datos de menor calidad terminan rindiendo mejor. |
| [22:54](https://www.youtube.com/watch?v=5sxHosTLPF8&t=1374s) | **Duplicados exactos y casi duplicados** | Se motiva la deduplicación con ejemplos (mirrors, licencias, templates, un texto repetido 61.000 veces en C4), sus beneficios y su relación con la decontaminación. |
| [27:14](https://www.youtube.com/watch?v=5sxHosTLPF8&t=1634s) | **Diseño de deduplicación y hash exacto** | Se discute el espacio de diseño (nivel de ítem, criterio de match) y la necesidad de algoritmos lineales con hashing, incluyendo el enfoque exacto de C4. |
| [31:32](https://www.youtube.com/watch?v=5sxHosTLPF8&t=1892s) | **Jaccard y MinHash** | Se define la similitud de Jaccard y se muestra cómo MinHash hace que la probabilidad de colisión sea igual a Jaccard, con una verificación en código. |
| [37:29](https://www.youtube.com/watch?v=5sxHosTLPF8&t=2249s) | **Locality-sensitive hashing con bandas** | Se usan b bandas de r hash functions para lograr una curva en S con transición de fase, y se analiza cómo mover el umbral variando b y r. |
| [49:10](https://www.youtube.com/watch?v=5sxHosTLPF8&t=2950s) | **Data mixing: estrategias básicas** | Se presentan las formas de combinar fuentes (vibes, uniforme, proporcional) y la tensión entre calidad, diversidad y tamaño finito de cada fuente. |
| [53:28](https://www.youtube.com/watch?v=5sxHosTLPF8&t=3208s) | **Epochs excesivos y UniMax** | Con un ejemplo numérico se ve que una mezcla ingenua repite 50 veces la fuente de alta calidad, y se introduce el cap de epochs de UniMax. |
| [1:00:00](https://www.youtube.com/watch?v=5sxHosTLPF8&t=3600s) | **Mixing por regresión (RegMix, Olmix)** | Se entrena un enjambre de modelos chicos con distintas mezclas, se ajusta una regresión mezcla-loss y se optimiza, con cuidados sobre overfitting a evals y generalización. |
| [1:06:27](https://www.youtube.com/watch?v=5sxHosTLPF8&t=3987s) | **Simulated epoching y resumen del mixing** | Se corrige el efecto de escala dividiendo las fuentes proporcionalmente en los runs chicos para simular la escasez de datos, y se responden preguntas sobre mezclas dentro de un dataset. |
| [1:12:50](https://www.youtube.com/watch?v=5sxHosTLPF8&t=4370s) | **Datos de post-training y OpenThoughts** | Se introduce el esquema de entornos, tareas y respuestas de un teacher, y se revisa OpenThoughts con sus hallazgos sobre fuentes, muestreo y teachers. |
| [1:17:40](https://www.youtube.com/watch?v=5sxHosTLPF8&t=4660s) | **Datos sintéticos para agentes de código** | Se repasan SWE-smith, SWE-Zero (trayectorias sin ejecución) y SWE-rebench, que escalan datos de ingeniería de software a millones de trayectorias. |
| [1:23:35](https://www.youtube.com/watch?v=5sxHosTLPF8&t=5015s) | **Resumen y cierre** | Se resumen filtrado, deduplicación, mixing y datos de post-training, destacando que el trabajo con datos es muy específico y requiere mirar ejemplos concretos. |

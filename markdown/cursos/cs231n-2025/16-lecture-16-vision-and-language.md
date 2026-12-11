# Lecture 16: Vision and Language

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 16 de 18 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=mQOK0Mfyrkk)

## Resumen

Clase invitada de Ranjay Krishna sobre multimodal foundation models. Recorre CLIP y CoCa para clasificación open-vocabulary, los modelos de visión y lenguaje (LLaVA, Flamingo, Molmo), Segment Anything como modelo de segmentación general y el chaining de modelos con programas (VisProg).

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** foundation models, CLIP, contrastive learning, zero-shot classification, hard negatives y compositionality, CoCa, LLaVA, Flamingo (gated cross-attention), Molmo y pointing, Segment Anything (SAM), chaining / VisProg, in-context learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mQOK0Mfyrkk) | **Presentación y qué son los foundation models** | Se presenta al invitado y se contrasta entrenar modelos por tarea con pre-entrenar un foundation model que se adapta con pocos datos. |
| [03:43](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=223s) | **Características de foundation models y roadmap** | Se describen sus rasgos (generalidad, muchos parámetros, mucha data, objetivo self-supervised) y se recorre qué se verá en la clase. |
| [04:16](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=256s) | **De SimCLR a CLIP: contrastive image-text** | Se extiende el objetivo contrastivo de SimCLR para embeber imágenes y texto en el mismo espacio con una pérdida simétrica. |
| [08:25](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=505s) | **Adaptar CLIP y clasificación zero-shot** | Se explica el uso del text encoder con prompts como 'a photo of a...' para hacer clasificación por nearest neighbor sin reentrenar. |
| [14:42](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=882s) | **Generalización de CLIP y el rol de la escala** | CLIP generaliza a datasets como ObjectNet y sketches gracias a la supervisión rica del texto y a los 400M de pares imagen-texto. |
| [18:19](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=1099s) | **CoCa y ventajas de CLIP** | CoCa suma un decoder de captioning al objetivo contrastivo y mejora los resultados; se listan las ventajas de CLIP como retrieval e inferencia rápida. |
| [21:00](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=1260s) | **Limitaciones de CLIP: composicionalidad y batch size** | CLIP falla en relaciones compositivas, depende de batches enormes y hard negatives, y carece de grounding y datos suficientes. |
| [25:43](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=1543s) | **Modelos multimodales de lenguaje y LLaVA** | Se introduce el next token prediction con tokens de imagen del CLIP encoder pasados por una capa lineal a un LLM. |
| [31:33](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=1893s) | **Flamingo y gated cross-attention** | Flamingo inyecta features visuales en cada capa del LLM con cross-attention y perceiver sampler, entrenado con datos intercalados imagen-texto. |
| [37:17](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2237s) | **Capacidades de Flamingo: diálogo y in-context** | Se muestran conversaciones multi-turno, múltiples imágenes y few-shot in-context learning para clasificación, OCR y matemática. |
| [41:01](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2461s) | **Modelos propietarios vs. open source** | Los benchmarks de QA visual muestran la gran brecha entre modelos cerrados (GPT, Gemini, Claude) y los abiertos, muchos de ellos destilados. |
| [43:33](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2613s) | **Molmo: modelo multimodal totalmente abierto** | Molmo se presenta como alternativa abierta (pesos, datos, código) que rivaliza con GPT-4o en evaluación humana con Elo. |
| [47:11](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2831s) | **Datos densos y grounding por pointing en Molmo** | El truco de Molmo es apuntar a los píxeles y usar 700K pares curados con descripciones habladas, no texto incidental de internet. |
| [50:54](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3054s) | **Aplicaciones de Molmo: pointing, SAM 2 y robótica** | Se muestran ejemplos de pointing en UI y conteo, chaining con SAM 2 y guía de un robot para mover una botella. |
| [54:03](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3243s) | **Segment Anything: arquitectura con prompts** | SAM combina image encoder, prompt encoder (puntos, cajas, texto) y decoder liviano que devuelve tres máscaras para resolver la ambigüedad. |
| [58:14](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3494s) | **Data engine de SAM** | Se construyó un dataset enorme de máscaras con un proceso iterativo human-in-the-loop y model-in-the-loop. |
| [1:00:20](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3620s) | **Chaining: combinar modelos entre sí** | Descripciones generadas por GPT mejoran la clasificación con CLIP en categorías raras al combinar fortalezas de distintos modelos. |
| [1:02:58](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3778s) | **VisProg: programas que encadenan modelos de visión** | Un LLM genera programas en Python que llaman a detectores y otros modelos, con costos de cómputo y ejemplos dinámicos in-context. |
| [1:06:39](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3999s) | **Resumen, alucinaciones y creación de herramientas** | Cierre con recapitulación y preguntas sobre cómo el pointing reduce alucinaciones, los verificadores y modelos que construyen sus propias herramientas. |

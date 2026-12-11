# No Language Left Behind: Scaling Human-Centered Machine Translation

**CS25 — Transformers United** · Clase 23 de 50 · 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=ckNMsUuLryM)

## Resumen

Angela Fan, investigadora de Meta AI, presenta el proyecto No Language Left Behind (NLLB), que busca ampliar la traducción automática a unos 200 idiomas, con foco en lenguas de bajos recursos. Recorre el enfoque centrado en hablantes, la construcción de datos de evaluación y entrenamiento (FLORES-200, minería de bitexts, LID), los desafíos de modelado multilingüe con mixture of experts y las métricas de evaluación automática y humana, además de preguntas del público.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Traducción automática neuronal (NMT), NLLB-200, FLORES-200, Minería de bitexts, Sentence encoders, Distilación multilingüe, Language identification (LID), Back-translation, Mixture of experts, Curriculum learning, BLEU y chrF, XSTS (evaluación humana)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ckNMsUuLryM) | **Introducción y presentación de Angela Fan** | Se presenta la oradora, su trabajo en Meta AI y la motivación personal de la traducción como aplicación comercial de la IA generativa. |
| [02:11](https://www.youtube.com/watch?v=ckNMsUuLryM&t=131s) | **Objetivo: duplicar la cobertura de idiomas** | Se plantea la meta de pasar de unos 100 idiomas a 200, priorizando traducciones de calidad utilizables y no solo declaradas como soportadas. |
| [05:18](https://www.youtube.com/watch?v=ckNMsUuLryM&t=318s) | **Entrevistas con hablantes de idiomas de bajos recursos** | Se describe el enfoque sociológico con 44 hablantes de 36 idiomas, sus temores sobre el declive de sus lenguas y la mala calidad de las herramientas existentes. |
| [06:53](https://www.youtube.com/watch?v=ckNMsUuLryM&t=413s) | **Dataset de evaluación FLORES-200** | Se explica FLORES como benchmark de traducción muchos-a-muchos, con documentos a nivel de párrafo y diversidad de dominios. |
| [10:00](https://www.youtube.com/watch?v=ckNMsUuLryM&t=600s) | **Control de calidad y estándares lingüísticos** | Se detalla el proceso de traducción, revisión independiente y reedición, junto con los desafíos de estandarizar idiomas como breton o arabe y sus variantes de escritura. |
| [13:08](https://www.youtube.com/watch?v=ckNMsUuLryM&t=788s) | **NLLB-Seed: datos semilla de alta calidad** | Se presenta un dataset pequeño de unas 6.000 oraciones por idioma, basado en artículos básicos de Wikipedia, para arrancar idiomas sin datos. |
| [14:44](https://www.youtube.com/watch?v=ckNMsUuLryM&t=884s) | **Minería de bitexts y sentence encoders** | Se explica la minería de pares de traducción sobre Common Crawl usando embeddings de oraciones, y el entrenamiento con MLM y distilación multilingüe para mejorar la calidad del matching. |
| [18:56](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1136s) | **Pipeline de datos: identificación de idioma y limpieza** | Se describe el modelo LID, mejorado con evaluación humana de errores, y el filtrado a gran escala que genera el corpus monolingüe. |
| [21:29](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1289s) | **Límites de los datos para lenguas de bajos recursos** | Se discute cómo la escasez de texto monolingüe, los scripts poco representados y el dominio limitado, como el religioso, frenan la calidad. |
| [23:01](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1381s) | **Desafíos del modelado multilingüe y seq2seq** | Se plantean tres problemas: el data augmentation para lenguas pobres, la interferencia entre idiomas y la capacidad del modelo, sobre una arquitectura encoder-decoder con atención. |
| [24:36](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1476s) | **Fuentes de datos y distribución de calidad** | Se comparan las fuentes (seed, datos públicos de OPUS, minería y back-translation) según su ruido y dependencia de modelos, y cómo se busca una distribución más uniforme. |
| [26:42](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1602s) | **Mixture of experts y overfitting** | Se muestra que los MoE escalan la capacidad pero sobreajustan fuertemente en idiomas de bajos recursos, y que hace falta regularización del gating y dropout. |
| [29:22](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1762s) | **Curriculum learning por recursos del idioma** | Se introducen los idiomas de bajos recursos más tarde en el entrenamiento, según el momento en que empiezan a sobreajustar. |
| [30:23](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1823s) | **Resultados en BLEU y chrF** | Se comparan los resultados con FLORES-101 y FLORES-200, con reglas de referencia (BLEU ±0.5 como ruido, cerca de 30 como umbral de uso) y comparación con Google Translate. |
| [33:31](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2011s) | **Evaluación humana con XSTS** | Se describe la metodología de evaluación humana comparable entre pares de idiomas, mostrando la mejora del modelo final frente a un baseline transformer con los mismos datos. |
| [36:15](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2175s) | **Toxicidad y seguridad del usuario** | Se explica por qué los errores de traducción importan (por ejemplo, un consejo sanitario mal traducido) y el desarrollo de listas de toxicidad culturalmente específicas para 200 idiomas. |
| [38:24](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2304s) | **Direcciones futuras y democratización** | Se proponen modelos multilingües más explícitos, soporte para lenguas habladas sin escritura y simplificar el pipeline para que otras comunidades puedan reproducirlo. |
| [41:39](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2499s) | **Preguntas sobre calidad, hablantes y pipeline** | Se responde sobre la consulta con hablantes nativos, la proporción de trabajo en datos versus modelado y qué es Common Crawl. |
| [45:20](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2720s) | **Preguntas sobre LLMs, zero-shot y fine-tuning** | Se comparan los LLMs como GPT-4 con los modelos de traducción, se aclaran los resultados zero-shot y se discute el fine-tuning por dominio. |
| [49:35](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2975s) | **Preguntas sobre speech y fine-tuning supervisado** | Se menciona SeamlessM4T para traducción de habla y se debate si el fine-tuning supervisado de LLMs sigue siendo necesario a medida que mejoran los modelos base. |
| [51:41](https://www.youtube.com/watch?v=ckNMsUuLryM&t=3101s) | **Cierre de la charla** | Se agradece a la oradora y se cierra la sesión con invitación a seguir en contacto. |

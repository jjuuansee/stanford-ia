# NLP Methods and Metrics, Part 3: Generation Metrics

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 41 de 50 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=DXz4IeOENiM)

## Resumen

La clase presenta métricas de evaluación para generación de texto, partiendo de la dificultad de que hay muchas formas válidas de decir lo mismo y de definir qué se quiere medir. Recorre perplexity, word error rate, BLEU y sus variantes basadas en referencias, luego métricas para NLG a partir de imágenes como CLIPScore, y cierra con la propuesta de métricas orientadas a la tarea.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** perplexity, cross-entropy loss, media geométrica de probabilidades, word error rate, distancia de edición entre strings, BLEU score, modified n-gram precision, brevity penalty, métricas basadas en referencias (ROUGE, METEOR), CIDEr y TF-IDF, BERTScore y weighted MaxSim, CLIPScore para NLG de imágenes, métricas orientadas a la tarea

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DXz4IeOENiM) | **Qué medir en generación de texto** | Se plantea que hay más de una forma efectiva de decir lo mismo, por lo que antes de elegir métricas hay que aclarar si se busca fluidez, veracidad o efectividad comunicativa. |
| [01:07](https://www.youtube.com/watch?v=DXz4IeOENiM&t=67s) | **Perplexity: definición y propiedades** | Se define perplexity como la media geométrica de las probabilidades por paso, su rango de 1 a infinito, y su equivalencia con la exponenciación del cross-entropy loss. |
| [02:39](https://www.youtube.com/watch?v=DXz4IeOENiM&t=159s) | **Limitaciones de perplexity al comparar** | Se muestra que perplexity depende del vocabulario (mapear todo a UNK da perplexity perfecta) y que no sirve para comparar datasets ni modelos sin mantener constantes la tokenización y los datos. |
| [03:41](https://www.youtube.com/watch?v=DXz4IeOENiM&t=221s) | **Word error rate y distancia entre textos** | Se presenta word error rate como familia de métricas parametrizada por una distancia entre strings, normalizada por la longitud de la referencia y promediada sobre el corpus. |
| [05:44](https://www.youtube.com/watch?v=DXz4IeOENiM&t=344s) | **BLEU: precisión modificada y brevity penalty** | Con un ejemplo de siete "the", se explica la modified n-gram precision contra múltiples referencias y cómo la brevity penalty equilibra la precisión con el recall. |
| [07:46](https://www.youtube.com/watch?v=DXz4IeOENiM&t=466s) | **BLEU: propiedades, debilidades y dominio** | Se revisan el rango de 0 a 1, la correlación débil con juicios humanos en traducción, la sensibilidad al orden de n-gramas y la inadecuación para diálogo según Liu et al. 2016. |
| [09:20](https://www.youtube.com/watch?v=DXz4IeOENiM&t=560s) | **Métricas basadas en referencias: ROUGE, METEOR, CIDEr** | Se describen ROUGE y METEOR (con stemming y sinónimos) y se pasa a espacios vectoriales con CIDEr usando TF-IDF y BERTScore usando weighted MaxSim a nivel token. |
| [10:24](https://www.youtube.com/watch?v=DXz4IeOENiM&t=624s) | **Métricas para NLG a partir de imágenes** | Se explica por qué las métricas de referencia no alcanzan para image captioning, se presenta CLIPScore como métrica sin referencias humanas y se critica por ignorar propósito y contexto. |
| [12:34](https://www.youtube.com/watch?v=DXz4IeOENiM&t=754s) | **Métricas orientadas a la tarea y comunicación** | Se propone evaluar según el objetivo de la generación, midiendo si un agente usa el texto para resolver la tarea, extrae la información esperada o toma la acción deseada. |

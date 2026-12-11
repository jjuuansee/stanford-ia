# Lecture 7 - Attention, Final Projects and LLM Intro

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 7 de 23 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=J7ruSOIzhrE)

## Resumen

La clase cubre la evaluación de traducción automática con la métrica BLEU, junto con sus límites, y la historia de la traducción neuronal. Después explica el mecanismo de attention: por qué surgió, cómo se calculan los scores y sus variantes. Cierra con la logística de los proyectos finales, incluidos el proyecto por defecto con BERT, las opciones de cómputo y los requisitos de la propuesta.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Traducción automática neuronal (NMT), Attention, BLEU, N-gramas, Penalización por brevedad, Softmax de attention, Dot-product attention, Bilinear (multiplicative) attention, Additive attention, Vanishing gradient, Proyecto final por defecto (BERT), Parameter-efficient fine-tuning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=J7ruSOIzhrE) | **Plan de la clase y repaso del modelo seq2seq** | Se presenta el plan del día y se recuerda el sistema encoder-decoder con LSTM que traduce una oración palabra por palabra. |
| [01:39](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=99s) | **Evaluación con BLEU: cálculo y limitaciones** | Se explica por qué hace falta una métrica automática, cómo BLEU compara n-gramas contra traducciones de referencia y qué problemas tiene, como la penalización por brevedad y la falta de una única respuesta correcta. |
| [08:32](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=512s) | **Historia de la traducción automática: de estadística a neuronal** | Se repasa el estancamiento de la traducción estadística basada en frases, el intento con enfoques sintácticos y el salto rápido que dio la NMT entre 2014 y 2016. |
| [11:48](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=708s) | **Origen de attention y el cuello de botella del encoder** | Se explica que attention se inventó en 2014 para la traducción neuronal, porque comprimir toda la oración en un único vector limita el modelo. |
| [14:26](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=866s) | **Cómo funciona attention paso a paso** | Se describe cómo el decoder usa su estado oculto como query, calcula scores contra cada estado del encoder, aplica softmax y arma un contexto como promedio ponderado para generar la siguiente palabra. |
| [21:49](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1309s) | **Impacto de attention: gradientes e interpretabilidad** | Se muestra por qué attention mejoró la NMT, cómo ayuda a mitigar el vanishing gradient con conexiones directas y cómo permite ver qué palabras se están traduciendo en cada paso. |
| [24:58](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1498s) | **Variantes de scoring: dot product, bilinear, low-rank y aditiva** | Se comparan las formas de calcular scores de attention: el producto punto simple, la versión bilineal con una matriz aprendida, su factorización de bajo rango y la atención aditiva con una pequeña red neuronal. |
| [33:20](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2000s) | **Attention general y el rol de la posición** | Se generaliza attention como búsqueda de información relevante sobre un conjunto de valores y se explica por qué las RNN no necesitan información posicional explícita, a diferencia de los transformers. |
| [36:55](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2215s) | **Notas del curso, honor code y expectativas de equipo** | Se detalla la ponderación de assignments y proyecto final, las reglas de colaboración y uso de código ajeno, el criterio de value add y las expectativas según el tamaño del equipo. |
| [43:17](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2597s) | **Proyecto por defecto con BERT frente a proyecto propio** | Se comparan las dos opciones de proyecto final, con sus restricciones de temas (lenguaje humano y redes neuronales), los criterios de evaluación y la advertencia de que el custom project tiene más varianza. |
| [48:34](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2914s) | **Escasez de GPU y alternativas de cómputo gratuito** | Se explica que hay menos créditos de nube disponibles que antes y se listan opciones como Google Colab, Kaggle Notebooks, Modal, SageMaker Studio Lab y los créditos de Together AI. |
| [53:26](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=3206s) | **Propuesta del proyecto: paper review, plan y ética** | Se detallan los entregables de la propuesta: un resumen crítico de dos páginas de un paper, el plan con datos, evaluación y baselines, y un párrafo de consideraciones éticas. |
| [1:00:54](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=3654s) | **Tipos de proyecto y ejemplos de trabajos anteriores** | Se describen los tipos de proyecto posibles (sistemas aplicados, arquitecturas nuevas, análisis e interpretabilidad, teóricos) y se dan ejemplos como reimplementaciones y proyectos de generación de código y catalogación con modelos visuales. |
| [1:09:51](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=4191s) | **Dónde buscar ideas y el cambio hacia modelos preentrenados** | Se indican fuentes para encontrar temas (ACL Anthology, NeurIPS, ICLR, arXiv, leaderboards) y se explica que hoy la mayoría de los proyectos usan modelos preentrenados con Hugging Face en lugar de diseñar arquitecturas propias. |
| [1:14:05](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=4445s) | **Escala realista y uso de APIs de LLM** | Se advierte que hay que ajustar el proyecto al cómputo disponible, que no se pueden entrenar modelos grandes y que usar APIs como GPT-4 o Claude es válido siempre que el proyecto tenga un aporte de investigación propio. |

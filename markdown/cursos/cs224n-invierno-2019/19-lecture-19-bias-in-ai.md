# Lecture 19 – Bias in AI

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 19 de 22 · 56 min · [Ver en YouTube](https://www.youtube.com/watch?v=XR8YSRcuVLE)

## Resumen

Margaret Mitchell (Google AI) explica cómo los sesgos humanos entran en los datos, la anotación, la interpretación y los modelos, y cómo se amplifican en un ciclo de retroalimentación. Presenta ejemplos como predictive policing, COMPAS y la predicción de rasgos a partir de rostros, y propone herramientas concretas: evaluación desagregada e interseccional, matrices de confusión para criterios de fairness, multi-task learning, adversarial training, datasheets y model cards.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Reporting bias, Teoría de prototipos, Selection bias, Out-group homogeneity bias, Automation bias, Feedback loop, Evaluación desagregada, Evaluación interseccional, Matriz de confusión, Equality of opportunity, Multi-task learning, Adversarial multi-task learning, Datasheets for datasets, Model cards, Subgroup AUC

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XR8YSRcuVLE) | **Presentación de la charla y su contexto** | Se presenta a Margaret Mitchell, investigadora de Google AI, y se anuncia el tema del sesgo en IA. |
| [00:36](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=36s) | **Prototipos y sesgo en el lenguaje: el ejemplo de las bananas** | Se explica la teoría de prototipos y por qué no mencionamos atributos típicos, como el amarillo de las bananas. |
| [03:49](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=229s) | **Reporting bias y lo que aprende un modelo del texto** | Se muestra que el texto sobrerrepresenta eventos atípicos como 'murder' frente a 'blinking', y que eso condiciona lo que aprende un modelo. |
| [05:24](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=324s) | **Sesgos en el pipeline de datos y anotación** | Se recorre el flujo de ML desde la recolección hasta la salida del modelo, identificando sesgos de estereotipos, muestreo y grupo (in-group/out-group). |
| [06:27](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=387s) | **Selection bias, homogeneidad y labels sesgados** | Se analizan la distribución geográfica de los anotadores de Mechanical Turk, la homogeneidad del out-group y las etiquetas sesgadas del concurso Inclusive Images. |
| [09:34](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=574s) | **Sesgos de interpretación, overgeneralization y correlación** | Se describen confirmation bias, overgeneralization, correlation fallacy y automation bias al interpretar resultados de modelos. |
| [12:17](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=737s) | **Bias network effect: la retroalimentación que amplifica sesgos** | Se explica cómo las salidas del modelo vuelven como datos de entrenamiento y amplifican los sesgos existentes. |
| [12:51](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=771s) | **Distintos significados de 'bias' y sesgo algorítmico** | Se distingue el sesgo estadístico, el término bias en regresión y los sesgos cognitivos, y se define el sesgo algorítmico como trato injusto hacia personas. |
| [14:58](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=898s) | **Predictive policing y predictive sentencing (COMPAS)** | Se analiza cómo los datos de arrestos realimentan el patrón de vigilancia y cómo COMPAS produce puntajes de reincidencia con sesgo racial. |
| [18:06](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=1086s) | **Predicción de criminalidad y orientación sexual desde rostros** | Se critican trabajos que predicen criminalidad o orientación a partir de fotos, mostrando que un árbol de decisión con maquillaje o anteojos logra resultados similares. |
| [23:50](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=1430s) | **Evaluación desagregada e interseccional** | Se propone evaluar por subgrupos e intersecciones (género y raza) en lugar de un único score, con el caso de Emma DeGraffenreid como ejemplo. |
| [27:02](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=1622s) | **Matriz de confusión y criterios de fairness** | Se relacionan recall, precision y falsos positivos/negativos con criterios como equality of opportunity y predictive parity, y se muestran trade-offs según el caso. |
| [31:16](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=1876s) | **Objetivos a corto, mediano y largo plazo en IA** | Se contrasta el optimum local de cada paper con el objetivo de largo plazo de un resultado positivo para las personas, y la necesidad de interdisciplina. |
| [33:32](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=2012s) | **Mejorar los datos: skews, hard test sets y Facets** | Se propone analizar skews y correlaciones, abandonar el split train/test único, usar conjuntos de prueba difíciles y la herramienta Facets. |
| [36:44](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=2204s) | **Datasheets for datasets** | Se plantea documentar anotadores, agreement, motivación y sesgos de cada dataset antes de publicarlo, porque ningún dataset es neutral. |
| [37:45](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=2265s) | **Bias mitigation e inclusión con multi-task learning** | Se presenta el caso clínico de riesgo suicida con multi-task learning, aprovechando la comorbilidad para mejorar con pocos datos. |
| [44:35](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=2675s) | **Adversarial multi-task learning y equality of opportunity** | Se explica cómo entrenar una cabeza para predecir un atributo sensible e invertir su gradiente para que la predicción principal sea independiente de él. |
| [46:37](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=2797s) | **Caso Conversation AI: toxicidad e identidades** | Se muestra cómo el modelo asocia términos como 'gay' con toxicidad, y cómo se mitigó con datos de Wikipedia, evaluación sintética y métricas de subgroup AUC. |
| [53:28](https://www.youtube.com/watch?v=XR8YSRcuVLE&t=3208s) | **Model cards y liberación responsable de modelos** | Se describe qué debe documentar una model card (uso previsto, métricas desagregadas, consideraciones éticas y limitaciones) y cierre de la charla. |

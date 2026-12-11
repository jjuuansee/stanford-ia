# Stanford - How Do We Make Human-Centered AI for Mental Health Prediction in Social Media Data?

**Videos sueltos de IA** · Clase 38 de 98 · 1 h 03 min · [Ver en YouTube](https://www.youtube.com/watch?v=DAaG6g5cSxE)

## Resumen

Stevie Thomas presenta su investigación en IA centrada en humanos para predecir salud mental a partir de redes sociales, con foco en el riesgo de suicidio y los trastornos alimentarios. Analiza una revisión sistemática de la literatura y una auditoría que muestra cómo la mala validez de constructo de los datos compromete los modelos. Cierra con propuestas de intervención en plataformas como TikTok y con preguntas éticas sobre autonomía, paternalismo y responsabilidad.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** validez de constructo, proxies de salud mental, autodeclaración diagnóstica, regex para construcción de datasets, falsos positivos y falsos negativos, temporalidad de los datos, F1 y clasificación binaria, regresión logística regularizada, garbage in, garbage out, datos sintéticos con LLMs, paternalismo y autonomía, intervenciones escalonadas (nudges), moderación de contenido, restricciones de APIs de plataformas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DAaG6g5cSxE) | **Presentación y advertencia sobre contenido sensible** | La oradora se presenta, avisa que tratará suicidio y trastornos alimentarios y da el encuadre general de su trabajo. |
| [01:11](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=71s) | **Crisis de salud mental y riesgo de suicidio** | Se presentan cifras de salud mental en EE. UU. y la dificultad de llegar a personas que sufren en silencio. |
| [02:44](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=164s) | **Detección de riesgo en redes: el caso de Facebook** | Se describe un modelo de random forest de Facebook que detectaba ideación suicida y derivaba casos para intervención. |
| [04:20](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=260s) | **Consecuencias de modelos malos y trabajo previo** | Se analizan los riesgos de sistemas de predicción deficientes y se muestran dos sistemas multimodales y de severidad construidos en el PhD. |
| [05:54](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=354s) | **Riesgos de LLMs y recomendaciones dañinas** | Se citan el caso de Koko con ChatGPT sin aviso y las recomendaciones de Amazon que promovían una combinación letal. |
| [08:27](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=507s) | **Visión de IA centrada en humanos y plan de la charla** | Se plantea cómo construir y evaluar sistemas de salud mental rigurosos, éticos y alineados con el bienestar, y se adelanta la estructura. |
| [10:00](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=600s) | **Presentación del grupo GroupLens y sus estudiantes** | Se presenta el grupo de investigación, su historia en HCI y recomendadores, y el trabajo de los estudiantes de doctorado. |
| [12:02](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=722s) | **Validez de constructo y revisión sistemática** | Se define la validez de constructo y se describe la revisión sistemática de más de 129 papers sobre predicción de salud mental en redes. |
| [15:08](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=908s) | **Proxies para medir salud mental en redes** | Se explica por qué se usan proxies (anotación, comunidades, hashtags, autodeclaraciones, keywords) en lugar de preguntar directamente a las personas. |
| [17:13](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=1033s) | **Qué se mide realmente: depresión y ansiedad** | Se cuestiona si los posts de comunidades de depresión o ansiedad representan el constructo clínico o cosas distintas. |
| [19:18](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=1158s) | **Falta de definiciones y prácticas de reporte** | Se muestra que casi ningún paper define qué entiende por ansiedad y que el reporte de prácticas se vuelve normativo sin resolver el problema. |
| [20:53](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=1253s) | **Objeciones: los LLM arreglan los datos** | Se discuten críticas de reviewers que sostienen que el buen rendimiento o los LLM eliminan los problemas de calidad de los datos. |
| [22:27](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=1347s) | **Auditoría con autodeclaraciones de trastornos alimentarios** | Se presenta la auditoría que usa autodeclaraciones diagnósticas como señal de referencia para predecir trastornos alimentarios. |
| [25:02](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=1502s) | **Regex y construcción del dataset desde Reddit** | Se explica el diseño de expresiones regulares para detectar autodeclaraciones, su validación humana y la armado del dataset de 292 usuarios. |
| [28:39](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=1719s) | **Diseño experimental y modelos interpretables** | Se describe el emparejamiento temporal de controles, el preprocesamiento sin palabras clave y los modelos probados con validación cruzada. |
| [32:17](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=1937s) | **Resultados y errores de temporalidad** | Se reportan F1 cercano a 0.91 y se muestra cómo los errores temporales hacen que el modelo sea difícil de auditar. |
| [37:25](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=2245s) | **Soluciones: triangulación y etiquetado con desacuerdo** | Se proponen triangular datasets y construir herramientas de anotación que admitan ambigüedad y desacuerdo entre expertos. |
| [41:02](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=2462s) | **Datos sintéticos y cambio de variable objetivo** | Se evalúa generar datos sintéticos con LLM y cuestionar el diagnóstico como target, usando enfoques multitarea. |
| [43:37](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=2617s) | **Estudio cualitativo sobre TikTok y bienestar** | Se resumen entrevistas que muestran beneficios y daños del feed de TikTok para personas con condiciones de salud mental. |
| [47:16](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=2836s) | **Diseño de intervenciones: pestañas y aventura** | Se presentan ideas co-diseñadas con participantes, como pestañas de control de recomendaciones y pausas tipo Choose Your Own Adventure. |
| [48:51](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=2931s) | **Acceso limitado a APIs de plataformas** | Se describen las trabas de TikTok, Reddit y Twitter/X para investigar y hacer intervenciones experimentales. |
| [50:55](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=3055s) | **Q&A: nuevos mapeos de síntomas y diagnóstico** | Se discute si conviene usar nuevas agrupaciones de síntomas derivadas de datos conductuales y de MRI en lugar del diagnóstico clásico. |
| [53:28](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=3208s) | **Falsos positivos y falsos negativos** | Se debate qué error es más costoso según la intervención y el impacto en el trabajo de moderación. |
| [55:35](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=3335s) | **Autonomía, paternalismo e intervención** | Se discute cuándo es legítimo intervenir sobre la autonomía de las personas y qué dice la literatura médica al respecto. |
| [58:43](https://www.youtube.com/watch?v=DAaG6g5cSxE&t=3523s) | **Responsabilidad, apoyo social y moderación comunitaria** | Se analizan intervenciones escalonadas, el riesgo de dejar de buscar apoyo en línea y el rol de comunidades como r/SuicideWatch. |

# Stanford Seminar - Lessons from evaluating and debugging healthcare AI in deployment

**CS521 — AI Safety Seminar** · Clase 7 de 8 · 57 min · [Ver en YouTube](https://www.youtube.com/watch?v=EDpklKP-Sm4)

## Resumen

La charla analiza cómo auditar y evaluar sistemas de IA antes y durante su despliegue, sobre todo en salud, donde el rendimiento agregado puede ocultar sesgos y errores de etiquetado. Presenta herramientas para auditar datasets (Data Shapley), interpretar modelos a nivel de neuronas y explicar errores en lenguaje natural mediante conceptos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** AUC y métricas agregadas, Caída de rendimiento al desplegar (distribution shift), Errores de etiquetado en datos de test, Auditoría de datasets, Data Shapley, Leave-one-out e influencia de datos, Neuron Shapley, Neuronas críticas y ablation, Correlaciones espurias, Explicaciones conceptuales contrafactuales, Vectores de concepto en el espacio de embeddings, CLIP y modelos multimodales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=EDpklKP-Sm4) | **Introducción: IA responsable y despliegue en salud** | Se presenta el objetivo de la charla y ejemplos de IA en salud: análisis de ecografías cardíacas, telemedicina y diseño de ensayos clínicos. |
| [03:47](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=227s) | **Caso dermatología: caída de AUC en pacientes de Stanford** | Tres algoritmos comerciales con AUC mayor a 0.9 en papers caen a cerca de 0.6 al probarlos con pacientes reales, y se analizan las causas posibles. |
| [11:32](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=692s) | **Sesgos en algoritmos aprobados por FDA** | Revisión de más de 100 algoritmos médicos aprobados por la FDA, la mayoría evaluados en un solo lugar y de forma retrospectiva. |
| [14:39](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=879s) | **Sesgos en modelos de lenguaje tipo GPT** | Se muestra cómo GPT genera contenido violento al completar frases sobre musulmanes, y que el sesgo es sistemático en las pruebas realizadas. |
| [17:44](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=1064s) | **Desafío de evaluar y monitorear IA en la práctica** | El foco pasa de entrenar modelos a probarlos y monitorearlos en uso real, y se anuncia el plan de la charla: datos y modelos. |
| [19:51](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=1191s) | **Auditoría de datasets de dermatología: públicos vs. privados** | Relevamiento de los datasets usados en papers de dermatología IA, con la mayoría entrenados sobre datasets pequeños y privados. |
| [23:27](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=1407s) | **Definición de auditoría de datos y limitaciones de leave-one-out** | Se propone atribuir el rendimiento del modelo a fuentes y puntos de datos, y se explica por qué quitar un solo dato da señales ruidosas en datasets grandes. |
| [27:06](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=1626s) | **Data Shapley: promedio del impacto en subconjuntos aleatorios** | Data Shapley promedia el efecto de agregar o quitar un dato en muchos subconjuntos aleatorios, lo que mejora la robustez estadística de la medición. |
| [28:44](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=1724s) | **Aplicaciones de Data Shapley: ruido, etiquetas erróneas y diversidad** | Los puntos con score negativo resultan ser mal anotados (en rayos X, cerca de 60% según radiólogos), y repesar los datos mejora el modelo sin recolectar datos nuevos. |
| [33:24](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=2004s) | **Desafíos abiertos: cómputo y base estadística de Data Shapley** | Se discuten el alto costo de calcular los scores en datasets grandes, las aproximaciones analíticas y la versión estadística que trata el score como variable aleatoria. |
| [35:31](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=2131s) | **Auditoría de modelos: neuron Shapley y neuronas críticas** | Se aplica la lógica de Shapley a neuronas individuales y se observa que muy pocas (unas 15 a 20) son responsables de las predicciones, sin necesidad de reentrenar. |
| [38:33](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=2313s) | **Qué detectan las neuronas críticas en las imágenes** | Se visualizan activaciones máximas de neuronas clave en un clasificador de volcanes, que detectan humo y montañas. |
| [42:42](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=2562s) | **Ubicación de neuronas y correlaciones espurias** | Las neuronas críticas suelen estar en capas intermedias, y un ejemplo con mancuernas muestra un atajo: el modelo detecta brazos en vez de la forma del objeto. |
| [46:21](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=2781s) | **Edición del modelo para reducir sesgos raciales** | Al anular las neuronas responsables de la disparidad en reconocimiento facial, sube la precisión en subgrupos minoritarios manteniendo la precisión general. |
| [46:51](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=2811s) | **Explicaciones conceptuales en lenguaje natural de errores** | Un explicador envuelve al clasificador y, usando una biblioteca de conceptos, dice qué cambio mínimo (color de piel, blur, zoom, pelo) habría corregido el error. |
| [51:26](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=3086s) | **Cierre: conclusiones y recursos** | Se resume que el desafío está en evaluar y monitorear los modelos, y se comparten papers y código disponibles en la web del grupo. |
| [53:27](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=3207s) | **Preguntas: neuronas en LLMs y origen de conceptos** | Se responde que el análisis de neuronas se aplicó sobre todo a modelos de visión, que su aplicación a LLMs está en curso, y cómo se obtienen los conceptos a partir de pocos ejemplos anotados. |
| [55:30](https://www.youtube.com/watch?v=EDpklKP-Sm4&t=3330s) | **Preguntas: aprendizaje supervisado de conceptos y CLIP** | Se mencionan ACE para descubrir conceptos y el uso de modelos multimodales como CLIP para ubicar conceptos visuales a partir del texto. |

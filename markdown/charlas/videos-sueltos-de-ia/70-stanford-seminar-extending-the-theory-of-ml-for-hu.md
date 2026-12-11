# Stanford Seminar - Extending the theory of ML for human-centric applications

**Videos sueltos de IA** · Clase 70 de 98 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=jrxCfAjkT_U)

## Resumen

La charla analiza cómo los sistemas de machine learning pueden tratar de forma desigual a distintos grupos demográficos, con ejemplos en publicidad, justicia penal, medicina, contratación y reconocimiento facial. Hacia el final, presenta un experimento sobre detección de peatones en conducción autónoma que muestra un peor rendimiento para personas de piel más oscura, y defiende la necesidad de evaluaciones independientes y rigurosas antes del despliegue.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Sesgo algorítmico, Fairness (equidad) en ML, Tasas de error por grupo demográfico, Datos de entrenamiento no representativos, Bucles de retroalimentación en predicción policial, Caja negra y opacidad de modelos propietarios, Validación y testing en entornos de despliegue, Average precision (AP) e IoU, Detección de peatones en conducción autónoma, Intervalos de confianza y significancia estadística, Sesgo humano frente a decisiones algorítmicas, Costos asimétricos de los errores

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jrxCfAjkT_U) | **Introducción y expectativas sobre el ML** | Se presenta el tema y se describe el entusiasmo por aplicar machine learning a casi cualquier dominio, desde casos triviales hasta decisiones serias. |
| [04:25](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=265s) | **Sesgos documentados en tecnologías de uso masivo** | Se repasan casos de publicidad laboral sesgada, software de justicia penal, etiquetado racista de Google y el sistema de contratación de Amazon. |
| [08:42](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=522s) | **Sesgo en medicina y sistemas propietarios** | Se muestra que la calidad de la atención médica varía según grupos demográficos y que los sistemas comerciales de ML suelen ser opacos y propietarios. |
| [13:09](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=789s) | **Reconocimiento facial y muestras poco representativas** | Se describe el caso de falsos positivos en el reconocimiento facial de Amazon y la necesidad de datos representativos en diagnósticos como el cáncer de piel. |
| [14:46](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=886s) | **Arrestos como señal para la predicción policial** | Se explica cómo usar historiales de arrestos para asignar policía genera bucles de retroalimentación que sobrerrepresentan ciertos barrios. |
| [16:24](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=984s) | **Causas posibles del sesgo y stakeholders** | Se discuten hipótesis como la elección de algoritmos, las distribuciones de features, la menor cantidad de datos en grupos chicos y quiénes participan en las decisiones de diseño. |
| [20:12](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=1212s) | **Validación en entornos similares al despliegue** | Se advierte que un modelo entrenado en un contexto puede fallar en otro por cambios de clima, infraestructura o población, y se insiste en testear en condiciones cercanas a las reales. |
| [24:50](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=1490s) | **Definiciones de injusticia: error frente a tasas de decisión** | Se distingue entre sistemas con tasas de error desiguales por grupo y sistemas que, sin errores, asignan resultados a ritmos distintos según el grupo. |
| [28:50](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=1730s) | **Jueces, sesgos humanos y herramientas de apoyo** | Se ejemplifica con jueces cuyas decisiones cambian según el momento del día o la información recibida, y se plantea la necesidad de pilotear las herramientas con sus usuarios reales. |
| [31:39](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=1899s) | **Confianza en algoritmos frente a decisiones humanas** | Se analiza por qué las personas cuestionan menos las predicciones de una máquina que las de otro humano y si los algoritmos reemplazan mejor o peor el juicio humano. |
| [44:17](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=2657s) | **Datos históricos y su impacto en los préstamos** | Se argumenta que la uniformidad de un modelo puede eliminar alternativas, como en el caso de los créditos hipotecarios históricamente negados a ciertos grupos. |
| [45:22](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=2722s) | **Marco legal y responsabilidad por decisiones automatizadas** | Se examina por qué el derecho tiene dificultades con sistemas sin intención clara, en qué áreas podría aplicarse y el caso de un auto autónomo con responsabilidad incierta. |
| [49:18](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=2958s) | **Costos asimétricos de los distintos tipos de error** | Se señala que el error promedio 0-1 rara vez es la métrica correcta, porque un falso negativo en un auto autónomo puede ser mucho más grave que un falso positivo. |
| [50:20](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=3020s) | **Detección de peatones: hipótesis y contexto** | Se presenta el trabajo reciente sobre detección de peatones y señales de tránsito, con la hipótesis de que el desempeño varía según el tono de piel. |
| [56:23](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=3383s) | **Metodología: datasets, modelos y métricas** | Se describen los modelos y datasets académicos usados, la anotación agregada de tono de piel y las métricas de average precision evaluadas por grupo. |
| [58:33](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=3513s) | **Resultados por tono de piel y limitaciones estadísticas** | Se muestra que la AP es algo mayor para peatones de piel clara, aunque sin intervalos de confianza y con la necesidad de unas 15.000 imágenes para una conclusión sólida. |
| [1:02:58](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=3778s) | **Posibles causas: contraste, oclusión y desbalance** | Se descartan como causas principales el contraste nocturno y la oclusión, y se señala que el dataset tiene una proporción de 3 a 4 veces más peatones de piel clara. |
| [1:05:34](https://www.youtube.com/watch?v=jrxCfAjkT_U&t=3934s) | **Conclusiones y llamado a evaluación independiente** | Se advierte que los datasets públicos pueden no representar bien a todos los peatones y se pide que las empresas financien evaluaciones independientes en contextos reales. |

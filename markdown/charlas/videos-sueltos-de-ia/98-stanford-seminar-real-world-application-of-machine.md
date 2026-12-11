# Stanford Seminar - Real World Application of Machine Learning for Social Change

**Videos sueltos de IA** · Clase 98 de 98 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=WK9ld7mQE00)

## Resumen

Charla de Christian Skullman (change.org) y Melanie Ward y Scott, ingenieros de datos, sobre cómo la plataforma pasó de segmentar campañas por causas a usar machine learning para decidir a qué usuarios enviar cada petición por email. Explican el modelo elegido (random forest), la arquitectura en AWS y un aumento del 30% en la tasa de firma.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Segmentación manual por causas, Targeting con machine learning, Regresión lineal, Regresión logística, Support Vector Machine (SVM), Random forest, Feature matrix (~500 features), Desbalance de clases, Validación cruzada, Selección de features, Amazon S3 como capa de estado, Procesamiento paralelo con Simple Workflow

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WK9ld7mQE00) | **Presentación de change.org y su alcance** | Christian Skullman presenta la plataforma, sus millones de usuarios y su misión de dar poder a cualquier persona para generar cambios. |
| [01:14](https://www.youtube.com/watch?v=WK9ld7mQE00&t=74s) | **Casos de petitions: Malala y Boy Scouts** | Se describen campañas exitosas como la de Malala para el Nobel de la Paz y la de Jennifer Tyrell contra la discriminación en los Boy Scouts. |
| [04:50](https://www.youtube.com/watch?v=WK9ld7mQE00&t=290s) | **Caso Matt Zeller y visa para intérprete afgano** | Matt Zeller impulsa una petition para acelerar la visa de su intérprete en Afganistán, lo que genera un movimiento de casos similares. |
| [07:26](https://www.youtube.com/watch?v=WK9ld7mQE00&t=446s) | **Impacto de las petitions y rol del equipo de email** | Se presentan cifras de firmas y victorias, y se explica que el equipo de email escala las petitions enviando correos a las audiencias adecuadas. |
| [10:30](https://www.youtube.com/watch?v=WK9ld7mQE00&t=630s) | **Segmentación por causas y sus limitaciones** | Se explica el sistema de 12 causas, el sesgo que producía en las pruebas y cómo forzaba envíos masivos poco efectivos. |
| [12:33](https://www.youtube.com/watch?v=WK9ld7mQE00&t=753s) | **Campaña de Alexandra sobre agresión sexual** | Una campaña sobre agresiones sexuales en campus tiene baja respuesta con segmentación manual y mejora mucho con el modelo de ML, llegando a más de 175.000 acciones. |
| [15:40](https://www.youtube.com/watch?v=WK9ld7mQE00&t=940s) | **Campaña Save Michaela y audiencias de salud** | Una petition para acceder a un fármaco experimental muestra que la segmentación por causa pierde usuarios interesados, y el ML alcanza más de 5 millones de envíos. |
| [16:44](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1004s) | **Límites del targeting manual: escala y cultura** | Se argumenta que el enfoque manual no escala cognitiva, humana, culturalmente ni en volumen de datos, y que el sistema MySQL empezaba a fallar. |
| [19:53](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1193s) | **Reflexión final sobre el caso Jennifer Tyrell** | Christian retoma el caso de Jennifer Tyrell y señala que, sin el algoritmo más fino, la escala y la diversidad de herramientas eran insuficientes. |
| [21:25](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1285s) | **Introducción a machine learning y regresión lineal** | Melanie Ward introduce qué es machine learning y explica la regresión lineal como punto de partida para predecir valores. |
| [23:01](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1381s) | **Objetivo de optimización y elección de features** | Se define como meta la tasa de firma por email y se describen las features de demografía, afinidad y actividad del usuario. |
| [24:35](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1475s) | **Regresión logística, SVM y desbalance de datos** | Se comparan logistic regression, support vector machines y SVDD, y se explica el problema de un dataset con solo 2% de positivos. |
| [28:13](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1693s) | **Árboles de decisión explicados con analogía médica** | Melanie usa la analogía de varios médicos que diagnostican y votan para explicar cómo funcionan los árboles de decisión. |
| [30:20](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1820s) | **Por qué elegir random forest** | Se destacan su interpretabilidad, la no necesidad de validación cruzada como en otros modelos, la selección de features y el manejo de tipos mixtos. |
| [31:23](https://www.youtube.com/watch?v=WK9ld7mQE00&t=1883s) | **Entrenamiento y asignación de campañas por usuario** | Se describe el piloto con 10 campañas, la definición de umbrales de conversión por campaña y la asignación de cada usuario a la campaña con mayor probabilidad. |
| [33:27](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2007s) | **Conductual versus demográfico y comparación de modelos** | Se concluye que los datos de comportamiento predicen mejor que los demográficos y que los tres algoritmos rinden dentro de un 5-10% de diferencia. |
| [34:30](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2070s) | **Arquitectura en AWS presentada por Scott** | Scott presenta la arquitectura basada en servicios de AWS y en S3 como capa de estado compartida entre módulos. |
| [36:32](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2192s) | **Extracción, verificación y feature matrix** | Se explica el pipeline que extrae y limpia datos de MySQL y proveedores externos, y genera una matriz dispersa de unas 500 features binarias cada dos semanas. |
| [38:36](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2316s) | **Predicción paralela con Simple Workflow** | Se describe cómo se levantan instancias en paralelo por campaña para calcular los random forest y luego agregar las predicciones. |
| [39:39](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2379s) | **Redshift y procesamiento fuera de banda** | Se explica el uso de Redshift para análisis offline y por qué el sistema corre de forma asincrónica, con logging centralizado. |
| [41:13](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2473s) | **Resultados: aumento de 30% en tasa de firma** | Se informa un aumento del 30% en la tasa de firma sin costo adicional, junto con mayor visibilidad del volumen por campaña. |
| [42:14](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2534s) | **Programa Engineers for Change y cierre expositivo** | Se presenta el programa de internado para estudiantes de Stanford orientado a construir tecnología para grupos desfavorecidos. |
| [43:48](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2628s) | **Preguntas: clasificación frente a filtrado colaborativo** | Se responde por qué se eligieron algoritmos de clasificación en lugar de sistemas recomendadores y se nota que el desempeño mejora tras cinco firmas. |
| [45:21](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2721s) | **Preguntas: curación de petitions y uso del modelo** | Se explica cómo el staff filtra las petitions orgánicas y cómo el equipo usa la herramienta para definir el nivel de confianza y los envíos. |
| [46:24](https://www.youtube.com/watch?v=WK9ld7mQE00&t=2784s) | **Cierre y agradecimientos** | Se cierra la sesión con el agradecimiento final al público y al orador. |

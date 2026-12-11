# Stanford Seminar - Human-AI Interaction Under Societal Disagreement

**Videos sueltos de IA** · Clase 44 de 98 · 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw)

## Resumen

La charla de Mitchell Gray (Stanford HCI) propone reconocer y representar los desacuerdos sociales en sistemas de IA, en lugar de ocultarlos bajo una etiqueta mayoritaria. Presenta jury learning, una arquitectura interactiva donde el practicante elige qué voces emula el modelo, y la deconvolución de métricas, que muestra cómo las métricas actuales sobrestiman el desempeño en tareas con desacuerdo. Cierra con una agenda de interacción, evaluación y datos, seguida de preguntas del público.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** desacuerdo societal, jury learning, ground truth agregado, intelligence augmentation, muestreo de jurados, falacia atomista, falacia ecológica, filtrado colaborativo, cold start, disagreement deconvolution, P flip (ruido de anotación), oracle classifier, ROC AUC

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw) | **Introducción con ChatGPT y la buena respuesta** | Se presenta el problema de que cada vez más tareas de IA dependen de quién responde, usando el ejemplo de una oda a la informática. |
| [02:18](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=138s) | **Desacuerdos en medicina, diseño y moderación** | Se muestran ejemplos de campos donde los expertos discrepan sobre la respuesta correcta, como los tumor boards, el diseño y la moderación de contenido. |
| [04:25](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=265s) | **Intelligence augmentation y representaciones del problema** | Se retoma la idea de intelligence augmentation y la tesis de Simon y Norman de que las representaciones moldean cómo pensamos y resolvemos problemas. |
| [07:32](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=452s) | **Ground truth y el problema del voto mayoritario** | Con un comentario tóxico como ejemplo, se muestra que el pipeline supervisado típico descarta a los anotadores disidentes y oculta la discrepancia. |
| [10:07](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=607s) | **Jury learning: el jurado como interfaz** | Se define jury learning como un clasificador que predice la respuesta de cada anotador y agrega según una composición de jurado que el practicante elige. |
| [12:43](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=763s) | **Selección de jurados, muestreo e incertidumbre** | Se explica cómo se eligen jurados desde los atributos del dataset, cómo se remuestrean juries paralelos y cómo la variación entre ellos mide la incertidumbre. |
| [15:18](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=918s) | **Falacias atomista y ecológica en el jurado** | Se describe cómo el sistema advierte cuando hay pocos anotadores de un grupo y cómo ubica a cada jurado dentro de la distribución de su población. |
| [16:20](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=980s) | **Predicción de anotadores con filtrado colaborativo** | El problema se formula como filtrado colaborativo con cold start, resuelto con una arquitectura híbrida que usa embeddings de un LLM preentrenado. |
| [18:54](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=1134s) | **Resultados técnicos y estudio con moderadores** | Jury learning reduce el error absoluto frente a un clasificador estándar, y 18 moderadores de Reddit y Discord armaron juries que cambiaron el 14% de las decisiones. |
| [21:56](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=1316s) | **Juries contrafactuales, límites y sesgos del jurado** | Se muestran juries contrafactuales resueltos como programa cuadrático y se discuten los sesgos de los jurados y el hecho de que el dataset ya tiene un jurado implícito. |
| [26:38](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=1598s) | **Evaluación cuando el modelo no puede cambiar** | Se plantea que las métricas actuales aplanan las opiniones en una sola etiqueta por ejemplo, ocultando la experiencia de usuario real. |
| [32:17](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=1937s) | **Deconvolución: separar ruido de desacuerdo genuino** | Se modela cada anotador con una creencia estable y una probabilidad P flip de cambiar su respuesta, estimada con datos test-retest o filtrado colaborativo. |
| [36:28](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=2188s) | **Métricas infladas: ROC de 0.95 a 0.73** | Al corregir por desacuerdo, el ROC AUC de toxicidad baja de 0.95 a 0.73, y un clasificador oracle muestra que el techo de la tarea ya está alcanzado. |
| [38:31](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=2311s) | **Conclusiones y agenda de human-AI interaction** | Se resume el aporte en interacción, modelos y métricas, y se proponen líneas futuras como modelar cómo razonan los expertos y descubrir voces faltantes en los datos. |
| [44:42](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=2682s) | **Preguntas sobre el techo de las métricas** | Se discute si hay que redefinir qué significa un buen resultado cuando el máximo posible está limitado por el desacuerdo, y cómo se tratan los datasets con diversidad dentro de cada grupo. |
| [47:47](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=2867s) | **Preguntas sobre deliberación y consejos a estudiantes** | Se discute la deliberación como parte faltante de la metáfora del jurado y se comparte un consejo a los doctorandos sobre tomar grandes desafíos. |
| [50:56](https://www.youtube.com/watch?v=Y3Kj_2ZNRfw&t=3056s) | **Pregunta final sobre objetivos mayoritarios y cierre** | Se aclara que el ejemplo de Kaggle muestra un rendimiento aparente y no real, y el moderador agradece la charla para cerrar el evento. |

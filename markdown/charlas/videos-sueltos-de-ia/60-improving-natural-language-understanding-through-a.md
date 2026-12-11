# Improving Natural Language Understanding through Adversarial Testing

**Videos sueltos de IA** · Clase 60 de 98 · 59 min · [Ver en YouTube](https://www.youtube.com/watch?v=mpChI7y48Z0)

## Resumen

Chris Potts presenta una charla sobre el estado del procesamiento de lenguaje natural (NLU), con foco en la tarea de natural language inference (NLI). Argumenta que, aunque los sistemas superan benchmarks clásicos, fallan ante ejemplos adversariales, y propone el adversarial testing como forma de evaluar y mejorar la generalización. Luego se presentan el formato del curso XCS224U y dos proyectos finales de estudiantes.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** adversarial testing, natural language inference (NLI), benchmarks y sistemas superhumanos, SNLI y MultiNLI, partición train/test, sustitución léxica con WordNet, transformers (RoBERTa, BERT), ANLI y human-in-the-loop, GloVe y word-level entailment, fallas de comprensión superficial, bake-offs y proyectos del curso, grafos de conocimiento para QA

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mpChI7y48Z0) | **Presentación del orador y encuadre de la charla** | Se presenta a Chris Potts y se anuncia que la charla tratará la edad dorada del NLU y el adversarial testing. |
| [01:11](https://www.youtube.com/watch?v=mpChI7y48Z0&t=71s) | **Una edad dorada para el NLU** | Se plantea que el área vivió cambios cualitativos en los últimos 15 años, aunque quedan problemas de investigación abiertos. |
| [02:13](https://www.youtube.com/watch?v=mpChI7y48Z0&t=133s) | **Asistentes de voz y traducción automática** | Se muestran ejemplos de asistentes como Siri y Google Home, y de Google Translate, con buena calidad frente a estándares previos. |
| [04:48](https://www.youtube.com/watch?v=mpChI7y48Z0&t=288s) | **Image captioning y el caso Watson** | Se describen los avances en generación de descripciones de imágenes y en la victoria de Watson en Jeopardy como hitos de question answering. |
| [06:19](https://www.youtube.com/watch?v=mpChI7y48Z0&t=379s) | **La tarea de natural language inference** | Se define NLI como clasificar pares premisa-hipótesis en entailment, neutral o contradiction, con ejemplos ilustrativos. |
| [07:19](https://www.youtube.com/watch?v=mpChI7y48Z0&t=439s) | **Benchmarks SNLI y MultiNLI** | Se muestra la evolución del F1 en SNLI y MultiNLI, con sistemas que superan la estimación de desempeño humano en esos datasets. |
| [10:27](https://www.youtube.com/watch?v=mpChI7y48Z0&t=627s) | **Superinteligencia frente al alcance real** | Se menciona el libro de Bostrom sobre superinteligencia y se advierte que superar un benchmark no implica superar a humanos en sentido amplio. |
| [10:58](https://www.youtube.com/watch?v=mpChI7y48Z0&t=658s) | **Detrás de la cortina: asistentes de voz** | Se analizan ejemplos cómicos de Siri que muestran keyword matching superficial en vez de comprensión profunda. |
| [13:00](https://www.youtube.com/watch?v=mpChI7y48Z0&t=780s) | **Fallas de comprensión en traducción, captioning y Watson** | Se muestra que la traducción produce oraciones fluidas ante entradas aleatorias, que el captioning falla en escenas simples y que Watson responde de forma superficial. |
| [15:03](https://www.youtube.com/watch?v=mpChI7y48Z0&t=903s) | **Dos perspectivas opuestas sobre la IA** | Se contrastan la visión de Bostrom con la visión más moderada del libro de Daniel Wilson sobre robots. |
| [15:33](https://www.youtube.com/watch?v=mpChI7y48Z0&t=933s) | **Evaluación estándar: train, dev y test** | Se describe el protocolo habitual de partir datos, desarrollar en train y evaluar una sola vez en un test reservado, y sus límites de generalización. |
| [17:04](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1024s) | **Adversarial testing: un nuevo protocolo** | Se propone agregar un test set adversarial diseñado a partir de las debilidades del sistema, reportando el desempeño sobre él. |
| [18:07](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1087s) | **Caso Glockner: sustituciones léxicas en NLI** | Se muestra cómo reemplazar sad por unhappy o wine por champagne cambia predicciones de modelos buenos, con caídas de hasta 30 puntos. |
| [20:41](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1241s) | **Transformers como RoBERTa frente al test adversarial** | Se evalúa RoBERTa preentrenado en el dataset de Glockner, con una mejora notable respecto de dos años antes. |
| [22:16](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1336s) | **ANLI: adversarios dentro del ciclo de entrenamiento** | Se explica el proceso human-in-the-loop donde anotadores escriben hipótesis hasta engañar al modelo, y se muestran los resultados bajos del estado del arte. |
| [23:50](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1430s) | **Temas, assignments y bake-offs del curso** | Se resumen los tópicos del curso, el formato hands-on con cuatro assignments, bake-offs y el proyecto final guiado por un mentor. |
| [25:54](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1554s) | **Bake-off de entailment léxico con GloVe** | Se presenta una versión a nivel palabra de NLI con vocabularios disjuntos entre train y test para forzar conocimiento léxico generalizable. |
| [26:55](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1615s) | **Código base en PyTorch y grafo computacional** | Se muestra cómo el código del curso separa la construcción del grafo de la optimización, para experimentar con redes profundas. |
| [28:58](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1738s) | **Bake-off de generación de descripciones de colores** | Se introduce una tarea de NLG con encoder-decoder que describe parches de color en contexto, conectando lenguaje con información no lingüística. |
| [29:28](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1768s) | **Cierre de la charla y propósito del curso** | Se reafirma que el campo está en una etapa de bases sólidas para avances futuros y que el objetivo es formar investigadores responsables. |
| [31:02](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1862s) | **Presentación de proyectos finales** | Se introduce la sesión de proyectos de estudiantes y se invita a consultar los cursos de la certificación en IA. |
| [31:32](https://www.youtube.com/watch?v=mpChI7y48Z0&t=1892s) | **Proyecto de Gokan: adversarial NLI con transformers** | Se evalúan BERT, RoBERTa y XLNet sobre un dataset adversarial multi-ronda, con F1 por debajo del 50% y ensembles que apenas llegan al 51%. |
| [40:24](https://www.youtube.com/watch?v=mpChI7y48Z0&t=2424s) | **Proyecto de Mohan: QA sobre grafos de conocimiento** | Se compara un enfoque de knowledge graph con embeddings contextuales frente al baseline en Simple Questions, con mejora marginal y mayor costo de tiempo. |
| [49:09](https://www.youtube.com/watch?v=mpChI7y48Z0&t=2949s) | **Preguntas: adversarios, GANs, ELECTRA y deep RL** | Se responde sobre generación de ejemplos adversariales con humanos, modelos y GANs, sobre si ELECTRA es más robusto y sobre el rol del reinforcement learning. |
| [55:52](https://www.youtube.com/watch?v=mpChI7y48Z0&t=3352s) | **Predicciones sobre el futuro del NLU** | Se anticipan avances en representaciones contextuales, lenguaje fundamentado, multimodalidad y mayor cobertura de idiomas distintos del inglés. |
| [58:27](https://www.youtube.com/watch?v=mpChI7y48Z0&t=3507s) | **Agradecimientos y cierre del webinar** | Se agradece a los oradores y a los equipos de proyecto, y se invita a consultar los cursos de la certificación. |

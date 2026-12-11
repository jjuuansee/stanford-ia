# Lecture 1  –  NLU Course Overview

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 1 de 15 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=tZ_Jrc_nRJY)

## Resumen

Bill MacCartney y Chris Potts presentan el curso CS224U sobre Natural Language Understanding en Stanford. Discuten por qué estudiar NLU (objetivos científicos frente a tecnológicos), qué criterios sirven para decir que un sistema 'entiende', y un repaso histórico y de aplicaciones reales con sus limitaciones. Luego explican la organización del curso: assignments, bake-offs, proyecto final y logística técnica.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Natural Language Understanding (NLU), Objetivos científicos vs. tecnológicos, Cheap tricks (Levesque), Test de Turing, Sala china de Searle, Truth conditions y entailments, Reference resolution, Conversational search, Semantic parsing, Sentiment analysis, Vector space models, Bake-off

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tZ_Jrc_nRJY) | **Bienvenida y presentación de los docentes** | Se presenta el curso CS224U y el tema central, y los docentes Bill MacCartney y Chris Potts se presentan con su experiencia en industria. |
| [01:40](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=100s) | **Motivaciones para estudiar NLU y objetivos científicos** | Se listan motivaciones como entender la cognición humana, construir agentes conversacionales y avanzar hacia la IA general, y se distingue entre objetivos científicos y tecnológicos citando a James Allen. |
| [07:44](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=464s) | **Cheap tricks y perspectiva tecnológica del curso** | Se explica la crítica de Hector Levesque a las 'cheap tricks' y se aclara que el curso adopta principalmente la mirada del tecnólogo. |
| [08:17](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=497s) | **Criterios para decir que un sistema entiende** | Se discuten criterios como las truth conditions, los entailments, responder de forma apropiada o traducir, y se cuestiona si las opiniones o emociones pueden especificarse así. |
| [14:39](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=879s) | **Test de Turing y sala china de Searle** | Se contrapone la visión conductista de Turing con el argumento de Searle de que comportarse como si se entendiera no implica entender, y se incluye la cita de Chomsky. |
| [20:37](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=1237s) | **Breve historia de la NLU** | Se recorre la era de SHRDLU, la revolución estadística de los 90, el resurgimiento reciente y el impacto del deep learning con Word2Vec, LSTMs y secuencia a secuencia. |
| [24:20](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=1460s) | **Asistentes conversacionales: arquitectura y limitaciones** | Se describe el pipeline de un asistente como Siri (ASR, preprocesamiento, intérprete, meaning representation y service manager) y se señalan sus límites. |
| [28:06](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=1686s) | **Diálogo de ejemplo y reference resolution** | Se analiza un diálogo sobre entradas de cine para mostrar el conocimiento de dominio, de discurso y del mundo que necesita un sistema para resolver referencias. |
| [30:11](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=1811s) | **Demo en vivo de Siri con el diálogo** | Se prueba el diálogo con Siri y se muestra cómo entiende la primera consulta pero falla en las referencias y en la compra de entradas, recurriendo a búsqueda web. |
| [33:21](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=2001s) | **Fallbacks de Siri, Colbert y Eliza** | Se comentan las respuestas absurdas de Siri en la sátira de Colbert y se compara su estrategia de fallback con el programa Eliza de los años 60, un 'cheap trick' según Levesque. |
| [36:33](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=2193s) | **Conversational search y semantic parsing en Google** | Se explica cómo el contexto conversacional y las consultas de acción o sin respuesta en una página requieren semantic parsing para mapear la consulta a una representación ejecutable. |
| [39:48](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=2388s) | **Sentiment analysis en reseñas y finanzas** | Se presentan usos de sentiment analysis en reseñas y redes sociales para marcas, y el caso fallido de predicción bursátil basada en Twitter. |
| [43:06](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=2586s) | **Trading automatizado y errores por noticias** | Se analiza cómo el trading automatizado usa texto para decidir, y se detallan los incidentes de United Airlines en 2008 y del hackeo de la AP en 2013. |
| [46:18](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=2778s) | **Niveles de significado y tipos de representación** | Se organizan los temas de NLU en semántica léxica, composicional y contextual, y se distinguen representaciones continuas (vectores) y discretas (triples, lógica). |
| [49:28](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=2968s) | **Temas transversales: composición semántica y aprendizaje** | Se plantean dos ejes del curso: cómo se componen los significados de palabras en frases y cómo aprender automáticamente los modelos a partir de datos. |
| [51:04](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=3064s) | **Objetivos del curso: habilidades y paper de proyecto** | Se explican las metas de dar herramientas aplicables y de lograr un proyecto final con calidad para un congreso de NLP. |
| [52:18](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=3138s) | **Assignments, bake-offs y ritmo semanal** | Chris Potts describe los cuatro assignments en Jupyter Notebooks, la lógica de baselines y sistemas originales, y las bake-offs con puntos extra. |
| [56:29](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=3389s) | **Formación de equipos y calificación** | Se explica cómo armar grupos en Canvas, que los equipos cambian por assignment y que la calificación de equipos es flexible. |
| [58:05](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=3485s) | **Proyecto final: lit review, protocolo, videos y paper** | Se describe cómo el proyecto se desarrolla en entregas: revisión bibliográfica, protocolo experimental, video presentación y paper final, y se fomenta publicar código y datos abiertos en GitHub. |
| [1:01:15](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=3675s) | **Presentación del equipo de TAs** | Los TAs presentes se presentan con sus intereses en NLU, y se menciona un TA virtual que participa por video. |
| [1:03:55](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=3835s) | **Diversidad de proyectos y canales de comunicación** | Se destaca la variedad de proyectos, desde deep learning hasta humanidades digitales, y se indica que el contacto con el staff es por Canvas, Piazza y el mail del equipo. |
| [1:05:26](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=3926s) | **Sesión de Python, Jupyter y entorno de trabajo** | Se anuncia una sesión de repaso de Python y Jupyter, y se indica cómo preparar el entorno con Anaconda, Python 3.7 y el repositorio de GitHub del curso. |
| [1:07:32](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=4052s) | **Recorrido por el sitio web y el cronograma** | Se muestra el sitio del curso con el cronograma por temas (vector space models, sentiment, relation extraction, NLI, semantic parsing), las lecturas y los screencasts. |
| [1:11:14](https://www.youtube.com/watch?v=tZ_Jrc_nRJY&t=4274s) | **Políticas, requisitos y preguntas finales** | Se remite a la página de políticas y requisitos del curso, se responden preguntas sobre bake-offs y se mencionan posibles créditos de cómputo en la nube para los proyectos. |

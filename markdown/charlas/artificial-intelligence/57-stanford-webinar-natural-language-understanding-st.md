# Stanford Webinar - Natural Language Understanding Student Project Showcase - Plus AI Program Q&A

**Artificial Intelligence** · Clase 57 de 58 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=asKwoOG6nHM)

## Resumen

Webinar de Stanford Online donde Steve Haraguchi presenta el programa profesional de IA y dos alumnos, Navdeep Jain y Annika, cuentan sus proyectos finales del curso CS224U (Natural Language Understanding). Navdeep trabajó en análisis de sentimiento con weak supervision sobre chats de atención al cliente, y Annika en detección de emociones adaptando el algoritmo SentProp con embeddings contextuales. La sesión cierra con preguntas sobre carga horaria, prerequisitos, orden de cursos y herramientas.

**Temas:** [Logística del curso](../../temas/logistica-del-curso.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Stanford Professional Certificate in AI, Natural Language Understanding (CS224U), Weak supervision, Contextual word representations (BERT, RoBERTa), Sentiment analysis, SentProp (label propagation), Embeddings estáticos vs. dinámicos, Seed words y diccionarios de emociones, NPS (Net Promoter Score), Google Cloud NLP API, CS224N vs. CS224U, Autograder y Jupyter notebooks

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=asKwoOG6nHM) | **Bienvenida y presentación del programa de IA** | Steve Haraguchi presenta el webinar, el programa de IA de Stanford y a los dos oradores que completaron el certificado. |
| [01:12](https://www.youtube.com/watch?v=asKwoOG6nHM&t=72s) | **Modelo del programa basado en cursos de posgrado** | Se explica que los cursos profesionales derivan de materiales de posgrado de Stanford, con ajustes de flexibilidad para profesionales. |
| [02:16](https://www.youtube.com/watch?v=asKwoOG6nHM&t=136s) | **Oferta de cursos y enfoque de implementación desde cero** | Se describen los cursos disponibles, la audiencia objetivo y la idea de construir algoritmos sin paquetes de alto nivel para entender lo que pasa por debajo. |
| [03:51](https://www.youtube.com/watch?v=asKwoOG6nHM&t=231s) | **Curso NLU, proyecto abierto y formato de la sesión** | Se presentan los temas del curso NLU, el proyecto final de elección libre (individual o grupal) y el orden de las presentaciones de los alumnos. |
| [06:28](https://www.youtube.com/watch?v=asKwoOG6nHM&t=388s) | **Presentación de Navdeep y su rol en Comcast** | Navdeep se presenta como lead research engineer en Comcast y es el tercer curso del certificado que cuenta. |
| [07:30](https://www.youtube.com/watch?v=asKwoOG6nHM&t=450s) | **Consejos sobre assignments y sistema original** | Navdeep recomienda invertir tiempo en los tres assignments y en crear un sistema original, porque el curso dura solo diez semanas. |
| [10:05](https://www.youtube.com/watch?v=asKwoOG6nHM&t=605s) | **Módulo de representaciones contextuales (BERT, RoBERTa)** | Navdeep destaca el módulo 4 como el más útil, por cómo funcionan y se usan modelos como BERT y RoBERTa. |
| [11:08](https://www.youtube.com/watch?v=asKwoOG6nHM&t=668s) | **Organización del tiempo y manejo de imprevistos** | Navdeep comenta que hay que anticiparse a los plazos y tener margen, porque su vida personal y su equipo le complicaron el cursado. |
| [12:12](https://www.youtube.com/watch?v=asKwoOG6nHM&t=732s) | **Fases de escritura del paper final** | Se describen las seis semanas de la fase de paper: literature review, experimental protocol y paper final, además de consejos sobre LaTeX. |
| [15:20](https://www.youtube.com/watch?v=asKwoOG6nHM&t=920s) | **Origen del proyecto de sentiment analysis en Comcast** | Navdeep explica cómo surgió la idea a partir de chats reales de atención al cliente sin etiquetar, con apoyo de su equipo de NLP y de un lab week. |
| [18:29](https://www.youtube.com/watch?v=asKwoOG6nHM&t=1109s) | **Weak supervision y benchmark contra Google NLP API** | Se explica por qué se usa weak supervision para generar etiquetas y cómo el método se compara con la API de Google para justificar construirlo internamente. |
| [20:36](https://www.youtube.com/watch?v=asKwoOG6nHM&t=1236s) | **Experiencia general en el programa** | Navdeep resume lo aprendido en los tres cursos, desde RNN y attention hasta el uso de la familia BERT, y la aplicación de attention en biometría de voz. |
| [23:14](https://www.youtube.com/watch?v=asKwoOG6nHM&t=1394s) | **Pregunta sobre el objetivo del análisis de sentimiento** | Navdeep responde que la meta es correlacionar el sentimiento de los chats con el NPS para entrenar agentes y mejorar la experiencia del usuario. |
| [25:16](https://www.youtube.com/watch?v=asKwoOG6nHM&t=1516s) | **Presentación de Annika y su trayectoria** | Annika explica que viene de ciencias sociales, sin formación en ingeniería, y cómo llegó al certificado desde la investigación en radicalización online. |
| [26:18](https://www.youtube.com/watch?v=asKwoOG6nHM&t=1578s) | **Proyecto de Annika: detección de emociones con SentProp** | Annika plantea su objetivo de adaptar el algoritmo SentProp de sentimiento a emociones como contempt, disgust y anger en comunidades extremistas. |
| [33:35](https://www.youtube.com/watch?v=asKwoOG6nHM&t=2015s) | **Hipótesis y uso de embeddings BERT estáticos** | Se presentan dos hipótesis: que SentProp sirve para emociones y que mejora con embeddings basados en transformers, convertidos a estáticos. |
| [36:42](https://www.youtube.com/watch?v=asKwoOG6nHM&t=2202s) | **Recursos: seed words, embeddings y datos de Reddit** | Annika detalla los insumos del proyecto: seed words tomadas de Webster, embeddings GloVe y Twitter GloVe, y datos de Reddit obtenidos con Pushshift. |
| [43:23](https://www.youtube.com/watch?v=asKwoOG6nHM&t=2603s) | **Funcionamiento del algoritmo y resultados** | Se explica cómo SentProp usa k-NN, random walks y seed words para generar diccionarios, y los resultados mixtos según el dominio. |
| [48:35](https://www.youtube.com/watch?v=asKwoOG6nHM&t=2915s) | **Trabajo pendiente y calidad del código** | Annika señala lo que le falta, como probar con BERTweet y a nivel de oración, y comparte su repositorio con código desordenado. |
| [50:09](https://www.youtube.com/watch?v=asKwoOG6nHM&t=3009s) | **Preguntas sobre carga horaria, orden y prerequisitos** | Se recomienda cursar de a un curso por vez, con matemática previa en calculus y álgebra lineal, y se comentan las dificultades de Annika con esa base. |
| [54:23](https://www.youtube.com/watch?v=asKwoOG6nHM&t=3263s) | **Entorno de trabajo, autograder y soporte** | Se explica que los assignments son en Python, con autograder, facilitadores y una comunidad en Slack para consultas. |
| [55:56](https://www.youtube.com/watch?v=asKwoOG6nHM&t=3356s) | **Diferencias entre CS224N y CS224U** | Navdeep explica que CS224N cubre la evolución del NLP desde los 90 hasta attention, y CS224U pasa a aplicar modelos transformer desde el primer assignment. |
| [59:04](https://www.youtube.com/watch?v=asKwoOG6nHM&t=3544s) | **Orden de cursos y consejos sobre Jupyter e IDE** | Annika recomienda empezar por CS224N y usar un IDE en lugar de Jupyter para depurar código escrito desde cero. |
| [1:01:08](https://www.youtube.com/watch?v=asKwoOG6nHM&t=3668s) | **Cierre del webinar y canales de contacto** | Se agradece a los oradores, se remite a las consultas al equipo del programa y se comparten perfiles de otros alumnos. |

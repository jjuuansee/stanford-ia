# Multimodal World Models for Drug Discovery,  Eshed Margalit of Noetik.ai

**CS25 — Transformers United** · Clase 39 de 50 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=8kXIaUM3h1E)

## Resumen

Eshed Margalit, ML scientist de Noetik, presenta cómo usar aprendizaje multimodal y transformers para construir world models de biología tumoral. Muestra modelos que combinan expresión génica espacial, imágenes H&E y proteínas para simular el efecto de fármacos y priorizar tratamientos. Cierra con las limitaciones de los datos de pacientes y las preguntas abiertas sobre privacidad, validación y agentes científicos.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** world models, aprendizaje multimodal, contrastive learning (CLIP, ImageBind), cross-attention, adaptive LayerNorm, masked autoencoders, spatial transcriptomics, H&E y immunofluorescence, simulación contrafactual y knockouts sintéticos, sparse autoencoders, inmunoterapia contra el cáncer, privacidad de datos hospitalarios (HIPAA)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4s) | **Presentación del speaker y agenda de la charla** | Se presenta el speaker, su formación en neurociencia computacional y el plan de la charla en tres partes. |
| [04:44](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=284s) | **Marco conceptual: world models multimodales** | Se define el world model como simulador del estado futuro del mundo y se explica por qué la percepción combina varias modalidades. |
| [07:26](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=446s) | **Traducción vs desambiguación entre modalidades** | Se distinguen dos razones para combinar modalidades: traducir información entre ellas o resolver ambigüedades que una sola no puede aclarar. |
| [10:01](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=601s) | **Espacios de embedding conjuntos (CLIP, ImageBind)** | Se explica el aprendizaje contrastivo que alinea imagen y texto, y su extensión a varias modalidades en ImageBind. |
| [13:42](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=822s) | **Fusión temprana, cross-attention y tokens** | Se repasan las opciones de fusión: concatenación directa, cross-attention entre streams y agregar tokens de otra modalidad a la secuencia, como en DALL-E 1. |
| [19:31](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1171s) | **Adaptive LayerNorm y preguntas sobre fusión** | Se muestra cómo un condicionamiento se proyecta a parámetros de escala y shift de la LayerNorm, seguido de preguntas sobre esa técnica. |
| [21:06](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1266s) | **Por qué los transformers sirven para investigación del cáncer** | Se argumenta que los transformers escalan bien, se adaptan a distintos tipos de datos y facilitan combinar mediciones heterogéneas. |
| [22:37](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1357s) | **Inmunoterapia y el cáncer como world model** | Se resume la base de la inmunoterapia y se plantea simular qué pasaría si un paciente recibe un fármaco determinado. |
| [25:12](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1512s) | **Datos de tejido: H&E, proteínas y spatial transcriptomics** | Se describe cómo se obtienen y alinean las muestras de tumor, con H&E, inmunofluorescencia de 16 proteínas, transcriptómica espacial y secuenciación genética. |
| [31:17](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1877s) | **Masked autoencoders sobre expresión génica celular** | Se explica el modelo de masked autoencoder que predice genes enmascarados en cada célula, con un enmascaramiento de más del 90% de los tokens. |
| [38:12](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2292s) | **Masking, contexto espacial y simulaciones contrafactuales** | Se explica por qué se usa masking alto, cómo se incorpora el contexto espacial de vecinos y cómo se simulan knockouts sintéticos. |
| [41:20](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2480s) | **Escala de datos y uso de datos sintéticos** | Se discute si los 8.000 pacientes alcanzan para cubrir la diversidad biológica y si los datos sintéticos ayudan. |
| [43:28](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2608s) | **Traducción de H&E a expresión génica (OCTO)** | Se presenta el modelo OCTO que predice la expresión de 1.000 genes a partir solo de la morfología H&E, con evaluación frente a marcadores tumorales. |
| [48:44](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2924s) | **Agrupamiento de pacientes y modelo de proteínas** | Se muestra cómo las predicciones de pacientes agrupadas recuperan mutaciones genéticas, y cómo un modelo similar predice imágenes de proteínas con tokens extra. |
| [51:19](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3079s) | **Simulación contrafactual del efecto de un fármaco** | Se comparan dos escenarios hipotéticos, subir o bajar un gen, y se mide el efecto en un marcador de inmunogenicidad tumoral. |
| [53:24](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3204s) | **Blogs de Noetik y modelado sobre puntos de RNA crudo** | Se comparten los blogs de investigación y se describe un modelo que trabaja directamente sobre la nube de puntos de transcritos sin asignarlos a células. |
| [55:35](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3335s) | **Interpretabilidad con sparse autoencoders** | Se muestra cómo los sparse autoencoders extraen conceptos recurrentes del modelo y permiten segmentación semántica para biólogos. |
| [56:40](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3400s) | **Desafíos abiertos del world model tumoral** | Se plantea que falta integrar escalas y modalidades y definir tareas de entrenamiento que aprendan biología específica de cada paciente. |
| [58:13](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3493s) | **Privacidad y datos aislados en hospitales** | Se discuten caminos para usar datos protegidos por HIPAA: métodos abiertos, servicios seguros y asociaciones formales. |
| [1:00:19](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3619s) | **Otras capas de datos y limitación de los snapshots** | Se responde sobre AlphaFold y otras capas de datos, y se explica que los datos vienen de tejido enfermo y faltan muestras de sistemas sanos. |
| [1:03:28](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3808s) | **Modelo de negocio de Noetik y validación in vivo** | Se explica que Noetik es full stack, con datos, ML y biólogos propios, y que el modelo sugiere experimentos en ratones y reanálisis de ensayos fallidos. |
| [1:05:34](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3934s) | **Ensayos clínicos y el rol futuro de los modelos** | Se responde si la IA reemplazará los ensayos clínicos y se plantea que la seguridad en humanos seguirá siendo necesaria. |
| [1:06:06](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3966s) | **Priorización de experimentos y agentes científicos** | Se discute cómo elegir qué simular primero, con expertos del dominio y LLMs con herramientas como posibles agentes científicos. |
| [1:07:42](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4062s) | **Prevención del cáncer, agentes y cierre** | Se responde sobre prevención y vacunas, la velocidad de los agentes para experimentos y se cierra con agradecimientos a la charla. |

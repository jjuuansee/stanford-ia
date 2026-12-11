# NLP with Deep Learning · Socially Intelligent NLP Systems

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 21 de 23 · 1 h 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=iXjtJmUQBZk)

## Resumen

Maarten Sap presenta su trabajo sobre sesgos sociales y toxicidad en NLP: cómo los datos reflejan desigualdades, cómo los detectores de hate speech discriminan por dialecto (AAE), y el formalismo Social Bias Frames. Cierra con PowerTransformer, un modelo no supervisado para reescribir texto y reducir sesgos de agencia y poder.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** Ciclo de desigualdad social en el texto, Toxicidad en modelos de lenguaje preentrenados, Sesgo racial en hate speech detection, African American English (AAE) como proxy de identidad, Equality of opportunity (falsos positivos), Priming de anotadores, Social Bias Frames, Connotation frames de poder y agencia, Debiasing controlable no supervisado, Vocab boosting en decodificación, Reconstrucción y paráfrasis como objetivos de entrenamiento, Moderación humana de contenido

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iXjtJmUQBZk) | **Presentación del orador y logística de preguntas** | Se presenta a Maarten Sap y se explican las reglas para hacer preguntas en vivo durante la charla. |
| [02:11](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=131s) | **El ciclo de desigualdad social en el texto** | Se plantea que el lenguaje refleja y a la vez influye en las desigualdades sociales entre grupos mayoritarios y minoritarios. |
| [04:48](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=288s) | **Riesgos de NLP que ignoran dinámicas sociales** | Se ilustra con ejemplos como el chatbot Tay, la generación de texto y la comprensión de texto cómo los datos sesgados producen comportamientos dañinos. |
| [06:54](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=414s) | **Modelos preentrenados y toxicidad en corpus web** | Se describe cómo los modelos tipo GPT aprenden de corpus masivos de internet y generan toxicidad muy rápidamente. |
| [09:31](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=571s) | **Detección de hate speech y límites de la moderación humana** | Se explica por qué las plataformas no pueden moderar solo con humanos y por qué la detección automática aparece como alternativa. |
| [13:14](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=794s) | **Sesgo racial y el dialecto AAE como proxy** | Se define el sesgo racial en detección de toxicidad y se justifica usar AAE como indicador de identidad racial, con sus limitaciones. |
| [18:29](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=1109s) | **Sesgo en datasets de hate speech y clasificadores** | Se muestran las tasas de tuits de AAE marcados como ofensivos y los falsos positivos de los clasificadores entrenados sobre estos datos. |
| [23:14](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=1394s) | **Generalización del sesgo y responsabilidad** | Se verifica que el sesgo se mantiene con raza autoreportada en otros corpus y se discute quién debe responder por los modelos sesgados. |
| [29:02](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=1742s) | **Priming de anotadores y actitudes que afectan las etiquetas** | Un estudio piloto muestra que informar dialecto o raza cambia las etiquetas de ofensividad, y que las creencias de los anotadores influyen en la toxicidad asignada. |
| [40:43](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=2443s) | **Reanotación, contexto y privacidad en la detección** | Se responde sobre traducir AAE a inglés estándar, la necesidad de modelos sensibles al contexto y los riesgos de inferir identidad desde tuits. |
| [44:22](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=2662s) | **Social Bias Frames: formalismo y estructura** | Se presenta Social Bias Frames como una forma estructurada de explicar qué sesgo implica un texto, con ejemplos de implicaturas. |
| [50:06](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3006s) | **Diseño del corpus de Social Bias Frames** | Se describen las variables de intención, in-group, interseccionalidad y la escala del corpus de anotaciones. |
| [52:13](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3133s) | **Modelo generativo para predecir Social Bias Frames** | Se linealizan los frames con tokens especiales, se entrena un modelo tipo GPT-2 y se fuerza la estructura después de la generación. |
| [53:48](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3228s) | **Resultados por variable y ejemplos de errores** | Se comparan los desempeños en intención, ofensividad y grupo objetivo, y se muestran errores con estereotipos positivos y dependencia de keywords. |
| [57:57](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3477s) | **Usos de Social Bias Frames en moderación y escritura** | Se propone usar las explicaciones para ayudar a moderadores, medir sexismo en corpus y dar retroalimentación a los autores. |
| [59:35](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3575s) | **Bienestar de anotadores y moderadores** | Se responde sobre cómo protegerse de los efectos emocionales de trabajar con contenido ofensivo, con consejos de pausas y apoyo. |
| [1:01:12](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3672s) | **Connotation frames de poder y agencia** | Se define el formalismo de connotation frames y se resume el análisis de guiones de cine que muestra menos agencia para personajes femeninos. |
| [1:04:19](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3859s) | **Desafío del debiasing controlable sin datos paralelos** | Se plantea reescribir oraciones con cambios mínimos de significado, sin pares de entrenamiento y con riesgo de baja fluidez en enfoques GAN. |
| [1:05:56](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=3956s) | **Arquitectura de PowerTransformer** | Se explica el enmascarado de marcadores de agencia, el modelo condicional tipo GPT y el objetivo conjunto de reconstrucción y paráfrasis. |
| [1:08:03](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=4083s) | **Ablations y evaluación humana de PowerTransformer** | Se muestran ganancias de vocab boosting y del objetivo conjunto, y una evaluación head-to-head sobre preservación de significado y agencia. |
| [1:10:06](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=4206s) | **Caso de estudio: reescritura de guiones de cine** | Se reescriben las líneas de personajes femeninos y se observa que su agencia pasa a superar la de los personajes masculinos. |
| [1:11:39](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=4299s) | **Direcciones futuras: contexto, steering y ciencias sociales** | Se mencionan sesgos contextuales en conversaciones (ToxiChat), steering de modelos con DExperts, filtros de datos de preentrenamiento y el puente con ciencias sociales y desinformación. |
| [1:17:27](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=4647s) | **Preguntas sobre evasión de la censura, niños y mal uso** | Se discute cómo los usuarios evaden la moderación por keywords, la regulación de contenido para niños y los posibles usos indebidos de la técnica. |
| [1:24:11](https://www.youtube.com/watch?v=iXjtJmUQBZk&t=5051s) | **Valores cambiantes, multimodalidad y cierre** | Se responde sobre adaptar los modelos a valores que cambian, la explicación de agencia por lexicón y la extensión a imágenes, y se cierra la charla. |

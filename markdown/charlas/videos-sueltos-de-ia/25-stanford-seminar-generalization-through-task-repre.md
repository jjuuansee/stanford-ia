# Stanford Seminar - Generalization through Task Representations with Foundation Models

**Videos sueltos de IA** · Clase 25 de 98 · 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=GFvWfFZAyWg)

## Resumen

La charla presenta el problema de generalizar entre tareas en robots de manipulación: qué es una tarea y cómo representarla para que un robot la pueda ejecutar en entornos nuevos. El expositor recorre su línea de trabajo, que va desde el uso de LLMs para planificar en lenguaje natural hasta representaciones espaciales y temporales como mapas de valor 3D, restricciones de puntos clave y afordancias aprendidas con DINOv2. Cierra con una discusión sobre cómo combinar el conocimiento simbólico de los foundation models con modelos del mundo espaciales.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** generalización entre tareas, representación de tareas, vision-language-action models, diffusion policies, LLM zero-shot para planificación, mapas de valor 3D, restricciones relacionales de puntos clave, constraint optimization solver, backtracking entre etapas, afordancias, DINOv2 features, imitation learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=GFvWfFZAyWg) | **Robots generalistas en mundo abierto y motivación** | Se plantea el objetivo de un robot doméstico que generalice entre entornos y tareas, y se recuerda un video antiguo de Stanford como referencia. |
| [01:12](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=72s) | **Avances recientes: diffusion policies y VLA** | Se repasan diffusion policies y modelos vision-language-action como pi0.5, y se señala que la generalización entre tareas sigue sin resolverse. |
| [02:15](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=135s) | **Qué es una tarea y por qué es difícil definirla** | Se argumenta que, en manipulación, descomponer una tarea en subtareas es complejo por dependencias geométricas y cinemáticas entre ellas. |
| [04:51](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=291s) | **LLMs para planificar tareas en lenguaje natural** | Se muestra el uso de LLMs en zero-shot para planificar en VirtualHome y las limitaciones de representar tareas espaciales solo con texto. |
| [07:59](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=479s) | **Box Poster: mapas de valor 3D generados por código** | Se explica cómo un LLM con un VLM genera código que construye un mapa de valor 3D sobre el espacio de trabajo, que luego se usa con motion planning. |
| [09:32](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=572s) | **ReKep: restricciones relacionales de puntos clave en el tiempo** | Se introduce la representación de tareas como secuencias de restricciones sobre keypoints que cubren espacio y tiempo, resueltas con un solver de optimización. |
| [12:08](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=728s) | **Ejemplo de verter té con restricciones y backtracking** | Se detalla cómo las restricciones de subobjetivo y de camino permiten al robot retroceder de etapa si una restricción deja de cumplirse. |
| [13:42](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=822s) | **Demostraciones de tareas complejas y plegado de ropa** | Se muestran resultados autónomos en tareas como reciclaje, colocar zapatos, plegar mantas y guardar libros, sin datos específicos de la tarea. |
| [14:13](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=853s) | **Preguntas sobre tracking con DINOv2** | Se responde cómo se hace el seguimiento de objetos proyectando features por píxel a 3D con similitud coseno y sus limitaciones ante oclusiones. |
| [15:46](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=946s) | **Evolución de la representación: de texto a espacio y tiempo** | Se resume el recorrido desde lenguaje natural hasta mapas 3D y restricciones temporales, y se anticipa la representación por afordancias a nivel píxel. |
| [16:17](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=977s) | **Afordancias como representación de tareas** | Se propone un pipeline autónomo que renderiza objetos, agrupa regiones con clustering y usa un VLM para asociar partes con tareas posibles. |
| [18:55](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=1135s) | **Políticas de imitación condicionadas por afordancias** | Se muestra que una política entrenada con estas afordancias generaliza a nuevas poses, instancias, categorías e instrucciones, a unos 200 Hz. |
| [19:59](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=1199s) | **Descomposición de demostraciones en espacio y tiempo** | Se explica cómo los foundation models segmentan demostraciones en subtareas y objetos relevantes para entrenar políticas que generalizan a horizontes más largos. |
| [21:32](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=1292s) | **Conclusiones: escalado de datos y modelos del mundo** | Se contrasta el enfoque de escalar datos de internet con la combinación de conocimiento simbólico de foundation models y un modelo del mundo espacial. |
| [24:09](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=1449s) | **Preguntas sobre motion planning frente a predicción** | Se discute si el planning es una buena interfaz con el LLM y cómo un modelo del mundo permitiría generar acciones mediante imaginación o RL. |
| [26:19](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=1579s) | **Preguntas sobre sobresegmentación y errores del VLM** | Se explica que se sobresegmenta el objeto y luego se elige la parte útil, y se mencionan errores de segmentación y mejoras de los VLM con nuevas versiones. |
| [27:55](https://www.youtube.com/watch?v=GFvWfFZAyWg&t=1675s) | **Clustering mean shift en el espacio de features** | Se aclara que el agrupamiento de regiones usa mean shift con un umbral en el espacio de features, ajustado empíricamente. |

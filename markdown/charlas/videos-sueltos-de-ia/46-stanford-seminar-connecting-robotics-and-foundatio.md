# Stanford Seminar - Connecting Robotics and Foundation Models, Brian Ichter of Google DeepMind

**Videos sueltos de IA** · Clase 46 de 98 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=wnPNRh-jtZM)

## Resumen

Brian Ichter (Google DeepMind) presenta cómo combinar foundation models con robótica: primero muestra un robot controlado por un LLM que escribe código, y después explica técnicas para anclar (grounding) el lenguaje en el entorno físico. El recorrido llega hasta RT-1 y PaLM-E, modelos que aprenden acciones de robot a partir de datos heterogéneos, y cierra con una sesión de preguntas.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Foundation models en robótica, Grounding del lenguaje en el entorno, SayCan y funciones de valor (value functions), Grounded decoding a nivel token, Inner monologue con feedback, Code as policies, RT-1 (behavioral cloning con Transformer), Datos heterogéneos y transfer entre robots, Diversidad de datos y generación con difusión, PaLM-E y catastrophic forgetting, Teleoperación como fuente de datos, Latencia y ejecución en la nube

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wnPNRh-jtZM) | **Demo de robot controlado por LLM con código** | Se muestra un robot que recibe órdenes en lenguaje natural, las traduce a código y ejecuta tareas como ordenar caramelos y figuras geométricas. |
| [02:23](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=143s) | **Por qué el grounding es un problema en robótica** | Se analizan los errores de la demo y se explica que el LLM no ve el entorno, lo que genera fallas simples de razonamiento espacial. |
| [05:29](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=329s) | **Foundation models frente a robot learning** | Se comparan los avances de los modelos de lenguaje y visión con los límites del aprendizaje robótico: pocos datos, tareas acotadas y poca interacción. |
| [08:37](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=517s) | **Anclar el LLM al mundo y sus capacidades** | Se plantea que el modelo necesita conocer el entorno y las habilidades del robot para convertir respuestas generales en acciones ejecutables. |
| [10:11](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=611s) | **SayCan: scoring de habilidades con value functions** | Se presenta SayCan, que combina la probabilidad de utilidad que da el LLM con la probabilidad de factibilidad que dan las funciones de valor. |
| [14:20](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=860s) | **Demo de SayCan y escalabilidad del enfoque** | Se muestra un video de SayCan resolviendo una tarea larga, y se advierte que enumerar habilidades no escala a mundos complejos. |
| [15:21](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=921s) | **Grounded decoding: sesgo a nivel token** | Se explica cómo sesgar la predicción del siguiente token con funciones de utilidad y seguridad, sin perder la expresividad del lenguaje. |
| [16:55](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1015s) | **Grounding como herramienta invocada por el LLM** | Se muestra cómo el modelo decide cuándo necesita anclarse en el mundo y consulta CLIP para recordar qué objetos vio antes. |
| [17:57](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1077s) | **Inner monologue con feedback del entorno** | Se describe cómo incorporar detección de objetos, detección de éxito y feedback humano en el prompt para que el robot corrija sus errores. |
| [20:30](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1230s) | **Límites del lenguaje y motivación para usar código** | Se argumenta que describir escenas o geometría en lenguaje natural es poco práctico, y que el código es una representación más adecuada para ejecutar acciones. |
| [21:32](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1292s) | **Code as policies: APIs y generación jerárquica** | Se explica cómo el LLM usa APIs de percepción, bucles y funciones propias, y genera código que se ejecuta directamente en el robot. |
| [23:38](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1418s) | **Resultados de code as policies en varios robots** | Se muestran ejemplos de control con distintos efectores y embodiments, y se discuten las limitaciones de escribir ciertas habilidades como código. |
| [24:40](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1480s) | **RT-1: política end-to-end con Transformer** | Se presenta RT-1, un Transformer que toma imágenes e instrucciones tokenizadas y predice acciones directamente, entrenado con más de 130.000 episodios de teleoperación. |
| [25:11](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1511s) | **Resultados y generalización de RT-1** | Se reportan tasas de éxito cercanas al 97% en tareas vistas y una capacidad razonable de generalizar a objetos, tareas y fondos no vistos. |
| [26:14](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1574s) | **Entrenamiento con datos heterogéneos y simulación** | Se muestra que sumar datos de simulación y de otro robot mejora mucho el éxito en objetos vistos solo en simulación, con transfer entre dominios. |
| [27:47](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1667s) | **La diversidad de datos como factor clave** | Se muestra que quitar datos de forma uniforme degrada menos el rendimiento que quitar tareas poco representadas, lo que indica que la diversidad es central. |
| [29:20](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1760s) | **Aumentar datos con modelos de difusión** | Se usa inpainting con modelos de difusión para imaginar escenas nuevas alrededor de las zonas relevantes de la tarea, sumando experiencia variada al entrenamiento. |
| [30:52](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=1852s) | **PaLM-E: modelo multimodal embodied** | Se presenta PaLM-E, que combina PaLM y ViT en un único modelo entrenado end-to-end con datos de internet y de robótica, con tokens de visión y texto. |
| [33:28](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2008s) | **Transfer positivo y olvido catastrófico** | Se muestra que entrenar con todos los datos mejora el rendimiento en cada tarea, y que en modelos más grandes casi no se pierde capacidad de lenguaje. |
| [34:30](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2070s) | **Ejemplos de razonamiento visual y control de robots** | Se muestran casos de razonamiento sobre imágenes y matemática, y PaLM-E comandando políticas de bajo nivel que se recuperan ante perturbaciones. |
| [36:34](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2194s) | **Conclusiones y próximos pasos en robótica** | Se plantea que el cuello de botella es la interacción física y que un modelo base embodied parece posible, dados el transfer positivo y la ingesta de datos heterogéneos. |
| [38:07](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2287s) | **Preguntas sobre fallas y seguridad** | Se discute qué tipo de errores ocurren, cómo el stack robótico evita daños y que, con mejores LLMs, los errores se desplazan hacia la política de bajo nivel. |
| [39:41](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2381s) | **Preguntas sobre teleoperación y sensores** | Se responde sobre la limitación de la teleoperación con controles básicos, el valor del haptic feedback y el uso de depth y torque frente a imágenes. |
| [42:23](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2543s) | **Hardware de consumo, latencia y datos de teleoperación** | Se discute si los modelos pueden correr en hardware pequeño, por qué la nube con baja latencia alcanza, y cómo se convierten las demos de teleoperación en pares imagen-acción. |
| [44:30](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2670s) | **RT-1 frente a PaLM-E y niveles de control** | Se explica que el controlador de bajo nivel de PaLM-E es RT-1, y que la elección entre más rendimiento y más generalización depende del nivel en que se entrena cada parte. |
| [46:35](https://www.youtube.com/watch?v=wnPNRh-jtZM&t=2795s) | **Pedir al robot objetos que no están en escena** | Se prueba en vivo qué pasa cuando se pide algo ausente, y se observa que el LLM responde que no hay ese objeto sin generar código. |

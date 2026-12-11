# Stanford Webinar - From Pixels to Human Impact: Unlocking Real-World Value with Computer Vision

**Artificial Intelligence** · Clase 36 de 58 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=YcTytFL1Bc0)

## Resumen

Charla de Ehsan Adeli (Stanford) sobre cómo la visión por computadora pasa de píxeles a impacto humano, con foco en salud. Presenta un recorrido histórico y técnico del campo y luego muestra sistemas de sensado y análisis de actividades en UCI y en hogares de adultos mayores, junto con los desafíos de privacidad, infraestructura y adopción.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Visión por computadora, Deep learning, AlexNet e ImageNet, CNNs, Transformers, Modelos generativos de difusión, Ambient intelligence, Activity parsing multi-actor, Benchmark MOMA, Hipergrafos de relaciones, Edge computing, Privacidad con lentes distorsionados

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=YcTytFL1Bc0) | **Presentación del orador y del curso** | Se presenta al profesor Adeli y se mencionan los cursos de deep learning for computer vision ofrecidos por Stanford. |
| [01:13](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=73s) | **De píxeles a impacto humano** | Se plantea que la visión por computadora busca conectar píxeles sin sentido con conceptos significativos y aplicaciones reales. |
| [02:48](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=168s) | **Ecosistema: IA, ML, deep learning y visión** | Se ubica la visión por computadora dentro de la IA, el machine learning y el deep learning, y su relación con otras disciplinas. |
| [04:22](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=262s) | **Historia de la visión por computadora** | Repaso desde los experimentos de neurociencia de Hubel y Wiesel hasta SIFT, la detección de rostros y los benchmarks como Caltech 101. |
| [06:27](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=387s) | **Deep learning, ImageNet y AlexNet** | Se explica por qué las redes profundas fracasaron antes por falta de datos y cómputo, y cómo AlexNet en 2012 marcó el punto de inflexión. |
| [08:04](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=484s) | **IA generativa y creatividad** | Se muestran modelos que generan imágenes a partir de texto y la IA como herramienta creativa. |
| [09:06](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=546s) | **Tareas, CNNs, RNNs y transformers** | Se describe la relación entre tareas y modelos, el rol de las CNNs y RNNs, y la llegada de los transformers. |
| [10:42](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=642s) | **Visión-lenguaje, 3D y IA encarnada** | Se revisan modelos de visión-lenguaje, la visión 3D y la IA encarnada, que da cuerpo a la visión en robots. |
| [12:18](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=738s) | **Ambient intelligence y objetivos en salud** | Se presenta la visión del grupo de usar sensores inteligentes para analizar actividades en espacios de cuidado y reducir carga de trabajo. |
| [14:55](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=895s) | **Cuatro pasos: de sensores a intervención** | Se describe la hoja de ruta: sensado, reconocimiento de actividades, integración clínica e intervención oportuna. |
| [18:03](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=1083s) | **Sensores y edge computing en UCI** | Se detalla el hardware con sensores RGB, de profundidad y térmicos, y el edge computer con GPU instalado en ocho cuartos del Stanford Hospital. |
| [20:13](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=1213s) | **Infraestructura HIPAA y flujo de datos** | Se explica cómo los datos viajan de forma segura desde el hospital hasta la nube de investigación cumpliendo HIPAA. |
| [21:14](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=1274s) | **Clinical Behavioral Atlas y taxonomía de UCI** | Se presenta el atlas jerárquico de comportamientos clínicos, desde bundles hasta acciones atómicas, y su aplicación en UCI. |
| [24:24](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=1464s) | **Activity parsing multi-actor e hiperaristas** | Se introduce el problema de activity parsing con múltiples actores y objetos, el benchmark MOMA y las relaciones de orden superior entre entidades. |
| [30:12](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=1812s) | **Resultados en UCI y analíticas automáticas** | Se muestran detecciones de cambios de posición, uso de EPP y medidas preventivas, con datos de ocho cuartos durante más de un año. |
| [34:22](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=2062s) | **Monitoreo de adultos mayores en casa** | Se explica por qué los wearables son limitados y cómo la visión permite monitorear actividades de vida diaria, marcha, sueño y alimentación. |
| [38:30](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=2310s) | **Síntomas neuropsiquiátricos y detección temprana de demencia** | Se propone detectar síntomas neuropsiquiátricos tempranos de demencia y Alzheimer con visión, como indicadores conductuales continuos. |
| [41:14](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=2474s) | **Diseño del estudio y diarios de vida diaria** | Se describe el diseño del estudio con cuestionarios clínicos y autoevaluaciones, y ejemplos de diarios de vida diaria en casos de depresión. |
| [43:52](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=2632s) | **Privacidad: inferencia local y lentes distorsionados** | Se explica que los modelos corren en el dispositivo sin transmitir píxeles y se muestra un lente con distorsión entrenado end-to-end que oculta la imagen a humanos pero no al reconocedor de acciones. |
| [50:10](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=3010s) | **Ética de la IA en salud y cierre técnico** | Se mencionan los seis estadios de problemas éticos identificados en el artículo de Lancet Digital Health y sus planes de mitigación. |
| [52:20](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=3140s) | **Q&A: desafíos de conectar datos con impacto real** | Se discuten los obstáculos de acceso a datos clínicos, la integración con sistemas de salud y la dependencia de GPUs en la nube. |
| [56:01](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=3361s) | **Q&A: adopción, confianza y privacidad** | Se responde sobre privacidad, arquitecturas y la adopción de estas tecnologías según la confianza en los sistemas de salud de cada país. |
| [59:43](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=3583s) | **Próximo paso: razonamiento en el espacio de píxeles** | Se argumenta que la IA actual razona sobre lenguaje y que el próximo avance será entender interacciones físicas, intenciones y la IA encarnada. |
| [1:01:47](https://www.youtube.com/watch?v=YcTytFL1Bc0&t=3707s) | **Cierre y despedida** | Se cierra la sesión agradeciendo al orador y a los participantes, y se despide la webinar. |

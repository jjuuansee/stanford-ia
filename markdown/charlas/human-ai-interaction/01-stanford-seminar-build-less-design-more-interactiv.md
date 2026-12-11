# Stanford Seminar - Build less, design more (interactive systems)

**Human-AI Interaction** · Clase 1 de 4 · 56 min · [Ver en YouTube](https://www.youtube.com/watch?v=6DIIkX19ihs)

## Resumen

Dominic Hawkins... 

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** APIs e interoperabilidad, Composición de componentes, Gramática de visualización (Vega-Lite), Any-widget, Mosaic y coordinador de consultas, DuckDB, Optimización M4, Pre-agregación de datos, Embedding Atlas, Data Navigator, Grafo de navegación accesible, Estándares y glue code

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6DIIkX19ihs) | **Presentación del autor y trabajo del grupo** | Se presenta el orador, su rol en CMU y Apple, y los proyectos de visualización e interacción que va a mostrar. |
| [03:21](https://www.youtube.com/watch?v=6DIIkX19ihs&t=201s) | **HCI como ciencia: ciclo hipótesis-experimento** | Se plantea que la investigación en HCI es un proceso científico cuyo ciclo de hipótesis, experimento y evaluación debería acelerarse. |
| [05:25](https://www.youtube.com/watch?v=6DIIkX19ihs&t=325s) | **Herramientas one-off frente a frameworks** | Se contrastan las herramientas descartables de cada paper con los frameworks y fundamentos reutilizables que pueden acelerar la investigación. |
| [06:59](https://www.youtube.com/watch?v=6DIIkX19ihs&t=419s) | **Composición de componentes y cita de Tukey** | Se defiende construir software a partir de componentes simples que se combinan en un espacio de diseño combinatorio, ilustrado con Vega-Lite. |
| [10:05](https://www.youtube.com/watch?v=6DIIkX19ihs&t=605s) | **Limitaciones de interoperabilidad de Vega-Lite** | Se reconoce que Vega-Lite compone bien sus partes pero se integra mal con React, D3 y otros ecosistemas, por lo que hace falta interoperabilidad. |
| [11:36](https://www.youtube.com/watch?v=6DIIkX19ihs&t=696s) | **Interfaces como frontera entre ambiente interno y externo** | Siguiendo a Herb Simon, se propone diseñar explícitamente el comportamiento y la interfaz de los artefactos en lugar de dejarlo como efecto de la implementación. |
| [13:40](https://www.youtube.com/watch?v=6DIIkX19ihs&t=820s) | **Estándares que reducen el glue code** | Se muestran HTTP, Apache Arrow, Language Server Protocol y SQL como ejemplos de interfaces compartidas que evitan implementar cada combinación. |
| [15:44](https://www.youtube.com/watch?v=6DIIkX19ihs&t=944s) | **APIs como invención y propuesta para papers** | Se argumenta que diseñar APIs es una actividad de investigación válida, y que los papers deberían dedicar más espacio al diseño de interfaces que a la implementación. |
| [17:46](https://www.youtube.com/watch?v=6DIIkX19ihs&t=1066s) | **Debate: costo de hacer software reutilizable** | Una pregunta del público plantea que volver componible un prototipo puede duplicar el tiempo y frenar la exploración ambiciosa, y el orador responde que las herramientas pueden reducir ese costo. |
| [19:19](https://www.youtube.com/watch?v=6DIIkX19ihs&t=1159s) | **Any-widget: especificación para widgets en notebooks** | Se explica cómo any-widget define un protocolo ES module único para crear widgets de JavaScript que funcionan en distintos front ends de Jupyter sin herramientas de build complejas. |
| [23:58](https://www.youtube.com/watch?v=6DIIkX19ihs&t=1438s) | **Arquitectura de Mosaic con coordinador y DuckDB** | Se describe Mosaic como framework entre clientes de visualización y una base de datos, con un coordinador que traduce interacciones en consultas SQL. |
| [27:35](https://www.youtube.com/watch?v=6DIIkX19ihs&t=1655s) | **Optimizaciones M4 y pre-agregación para interacciones** | Se muestran optimizaciones automáticas que reducen datos a renderizar y tablas pre-agregadas que hacen actualizaciones casi instantáneas sobre datasets grandes, con preguntas sobre latencia de red e imágenes. |
| [34:21](https://www.youtube.com/watch?v=6DIIkX19ihs&t=2061s) | **Mosaic en notebooks e interoperabilidad con Vega-Lite** | Se muestra cómo Mosaic se integra en Jupyter con any-widget y cómo puede combinarse con Vega-Lite y D3, con una API en Python próxima. |
| [35:24](https://www.youtube.com/watch?v=6DIIkX19ihs&t=2124s) | **Embedding Atlas y sus componentes reutilizables** | Se presenta Embedding Atlas como conjunto de componentes (tablas virtualizadas, vista de embeddings, gráficos) que se pueden combinar para distintos análisis. |
| [37:30](https://www.youtube.com/watch?v=6DIIkX19ihs&t=2250s) | **Demo de Embedding Atlas con dataset de vinos** | Se hace una demostración en vivo de zoom, densidad, filtros y selección de datos para análisis posterior en Python. |
| [40:08](https://www.youtube.com/watch?v=6DIIkX19ihs&t=2408s) | **Texture: exploración de corpus de texto** | Se explica por qué las columnas de texto requieren derivar palabras y tópicos en tablas unidas, y cómo Texture compone componentes existentes para análisis textual. |
| [44:14](https://www.youtube.com/watch?v=6DIIkX19ihs&t=2654s) | **Data Navigator: motivación en accesibilidad** | Se explica que el texto alternativo no alcanza para visualizaciones complejas y que hace falta permitir a usuarios de lectores de pantalla navegar los datos. |
| [45:47](https://www.youtube.com/watch?v=6DIIkX19ihs&t=2747s) | **Grafo accesible y desacople de estructura, input y render** | Se describe la representación de visualizaciones como grafos de nodos y aristas, con inputs y renderizado independientes del grafo. |
| [49:26](https://www.youtube.com/watch?v=6DIIkX19ihs&t=2966s) | **Demo de navegación con teclado y gestos** | Se muestra cómo navegar un gráfico de barras apilado con teclado y se mencionan entradas alternativas como cámara, voz o sensores. |
| [51:36](https://www.youtube.com/watch?v=6DIIkX19ihs&t=3096s) | **Preguntas sobre personalización y lectores de pantalla** | Se discute quién define los caminos de navegación, cómo personalizar inputs y si el framework sirve para lectores de pantalla y navegación de documentos. |
| [55:44](https://www.youtube.com/watch?v=6DIIkX19ihs&t=3344s) | **Cierre, recursos y agradecimiento** | Se resume la idea de diseñar software interoperable y se comparten links y papers mediante un código QR. |

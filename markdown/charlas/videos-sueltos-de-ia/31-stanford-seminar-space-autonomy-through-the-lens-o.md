# Stanford Seminar - Space Autonomy Through the Lens of Foundation Models

**Videos sueltos de IA** · Clase 31 de 98 · 40 min · [Ver en YouTube](https://www.youtube.com/watch?v=x30DJwgwwb8)

## Resumen

La charla presenta el trabajo del laboratorio de Mac Schwager en Stanford sobre cómo aprovechar foundation models para la autonomía espacial. Se abordan dos líneas: usar Transformers para generar trayectorias de naves que luego refina un optimizador numérico, y usar vision-language models (SpaceLAVA) para curación de datos y para planificación y monitoreo en robots lunares.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Foundation models, Trajectory optimization, Warm start, Transformers autorregresivos, Optimización numérica (SQP), Vision-language models, SpaceLAVA, Anotación automática con GPT-4, Escasez de datos espaciales, Ground-in-the-loop, Planificación de rutas para rovers, Sim-to-real gap

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=x30DJwgwwb8) | **Contexto y definición de foundation models** | Se presenta el laboratorio, la motivación de la autonomía espacial y qué se entiende por foundation model, entrenado a escala de internet con self-supervised learning. |
| [02:48](https://www.youtube.com/watch?v=x30DJwgwwb8&t=168s) | **Trayectorias espaciales y paradigma de warm start** | Se comparan los métodos de forma cerrada, optimización numérica y learning para trayectorias, y se propone usar redes para generar una buena solución inicial que luego refina un optimizador. |
| [06:27](https://www.youtube.com/watch?v=x30DJwgwwb8&t=387s) | **Transformers como predictores de secuencias** | Se explica que los Transformers predicen el siguiente elemento de una secuencia, y que estados y controles pueden tratarse como tokens en lugar de palabras. |
| [07:59](https://www.youtube.com/watch?v=x30DJwgwwb8&t=479s) | **ART: entrenamiento y pruebas en free flyer** | Se presenta el método ART, entrenado sobre trayectorias optimizadas, y sus resultados en un free flyer y en simulación de acoplamiento tipo rendezvous, con menor tiempo de cómputo y mejor costo. |
| [11:38](https://www.youtube.com/watch?v=x30DJwgwwb8&t=698s) | **Sentido común de VLMs y segundo bloque** | Se introduce el segundo bloque, que evalúa cómo los vision-language models con razonamiento de sentido común pueden usarse en todo el stack de autonomía espacial. |
| [13:11](https://www.youtube.com/watch?v=x30DJwgwwb8&t=791s) | **Tres desafíos de la robótica espacial** | Se señalan tres problemas: el alto costo de las operaciones con equipos en tierra, la generalización de conocimiento previo en entornos sin datos y la integración de múltiples modalidades de sensores. |
| [15:15](https://www.youtube.com/watch?v=x30DJwgwwb8&t=915s) | **SpaceLAVA: dataset y fine-tuning de un VLM** | Se describe la estrategia de generar un dataset multimodal específico de espacio y hacer fine-tuning de un VLM open source, manteniendo datos generales para no perder capacidades. |
| [17:17](https://www.youtube.com/watch?v=x30DJwgwwb8&t=1037s) | **Escasez de datos: anotación automática con GPT-4** | Se muestra cómo GPT-4 genera descripciones en lenguaje natural a partir de máscaras de segmentación de AI for Mars y crea unos 25k pares de preguntas y respuestas de astrofísica. |
| [20:24](https://www.youtube.com/watch?v=x30DJwgwwb8&t=1224s) | **Evaluación de SpaceLAVA frente a baselines** | Se comparan los resultados en tareas dentro y fuera de distribución, usando GPT-4 como juez, y se verifica que el modelo no pierde mucho conocimiento general. |
| [24:34](https://www.youtube.com/watch?v=x30DJwgwwb8&t=1474s) | **Caso lunar: GPT-4 como planificador y monitor** | Se muestra un rover lunar simulado en el que GPT-4 recibe imágenes y una ruta del equipo en tierra, detecta terreno riesgoso y propone un camino alternativo, y luego se cierran las conclusiones del bloque. |
| [30:19](https://www.youtube.com/watch?v=x30DJwgwwb8&t=1819s) | **Preguntas: sim-to-real y arquitectura unificada** | Se discute cómo tratar la brecha entre simulación y dinámica real con ruido en el entrenamiento, y si en el futuro un mismo modelo podrá generar texto y trayectorias. |
| [33:29](https://www.youtube.com/watch?v=x30DJwgwwb8&t=2009s) | **Comparación con vehículos autónomos y cómputo** | Se explica que el sector espacial es más conservador que el automotriz y que, con menos cómputo disponible, se sigue la práctica de programación convexa secuencial. |
| [36:07](https://www.youtube.com/watch?v=x30DJwgwwb8&t=2167s) | **Monitoreo de salud a bordo con foundation models** | Se plantea usar modelos de lenguaje para monitorear componentes, pedir chequeos al equipo humano y generar ejemplos adversarios para probar sistemas de visión satelital. |
| [37:42](https://www.youtube.com/watch?v=x30DJwgwwb8&t=2262s) | **Hardening del cómputo espacial y limitaciones** | Se responde que la menor potencia de cómputo en el espacio se debe tanto a la falta de mercado que justifique el rad-hardening como a limitaciones técnicas frente a la radiación. |
| [38:52](https://www.youtube.com/watch?v=x30DJwgwwb8&t=2332s) | **Consistencia de modelos chicos y lazo cerrado con ROS** | Se debate la inconsistencia de modelos pequeños ante entradas similares y la posibilidad de usar LLMs para generar código ROS, siempre con un ciclo de retroalimentación para validar. |

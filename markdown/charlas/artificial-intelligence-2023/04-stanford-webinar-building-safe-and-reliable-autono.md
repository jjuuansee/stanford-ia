# Stanford Webinar - Building Safe and Reliable Autonomous Systems

**Artificial Intelligence 2023** · Clase 4 de 4 · 43 min · [Ver en YouTube](https://www.youtube.com/watch?v=IDvdyv_49-M)

## Resumen

Charla de Anthony Corso, investigador de Stanford, sobre cómo construir y verificar sistemas autónomos seguros, como autos y aviones, donde los modelos de machine learning pueden fallar de forma inesperada. Repasa la robustez, los ataques adversarios, la evaluación de riesgos raros, la verificación formal y el monitoreo tras el despliegue. También presenta un curso corto sobre estos temas y discute riesgos sociales y de IA generativa.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Robustez ante cambios del entorno, Distribution shift, Ataques adversarios, Riesgo = probabilidad × consecuencias, Eventos raros y testeo con agentes adversarios, Verificación formal, Validación y verificación previa al despliegue, Cuantificación de incertidumbre, Runtime monitoring, Sesgos y equidad en datos, Riesgo existencial y desalineación, Fallback strategies

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IDvdyv_49-M) | **Presentación del orador y del seminario** | Se presenta a Anthony Corso y se anuncia un seminario sobre sistemas autónomos seguros que se dictará a fin de julio. |
| [01:42](https://www.youtube.com/watch?v=IDvdyv_49-M&t=102s) | **Trayectoria de Anthony en seguridad del transporte** | Anthony cuenta su trabajo en IA para mejorar la seguridad y eficiencia del transporte, y su tesis sobre cómo testear sistemas de alto riesgo. |
| [03:17](https://www.youtube.com/watch?v=IDvdyv_49-M&t=197s) | **Sistemas autónomos y fragilidad ante cambios del entorno** | Se define qué es un sistema autónomo y por qué los modelos de ML son frágiles: funcionan bien en laboratorio, pero fallan cuando el entorno cambia levemente, como en el caso de los peatones en otra zona geográfica. |
| [06:24](https://www.youtube.com/watch?v=IDvdyv_49-M&t=384s) | **IA más segura que humanos y riesgo a escala** | Se plantea que la IA puede superar a los humanos en tareas como salud o conducción, pero que al escalar un fallo afecta a muchísimas personas. |
| [07:57](https://www.youtube.com/watch?v=IDvdyv_49-M&t=477s) | **Ataques adversarios a sistemas de visión** | Se describe cómo un sticker en una señal de stop puede engañar a un modelo de visión, y por qué un mismo algoritmo compartido vuelve el riesgo más amplio. |
| [09:31](https://www.youtube.com/watch?v=IDvdyv_49-M&t=571s) | **Riesgo según consecuencias y contexto de uso** | Se explica que el riesgo combina probabilidad y gravedad del fallo, con ejemplos de aviación (FAA, una falla en mil millones de horas) frente a publicidad, y la importancia del entorno de operación. |
| [11:04](https://www.youtube.com/watch?v=IDvdyv_49-M&t=664s) | **Riesgo existencial y desalineación de objetivos** | Se resume el argumento del riesgo existencial por desalineación de objetivos y se aclara que la investigación de Anthony se centra en sistemas que ya existen en las calles. |
| [13:40](https://www.youtube.com/watch?v=IDvdyv_49-M&t=820s) | **Ética, equidad y sesgos en los datos** | Se plantea la equidad entre grupos como un caso de falta de robustez, originado en sesgos de los datasets y en correlaciones espurias de los modelos. |
| [14:41](https://www.youtube.com/watch?v=IDvdyv_49-M&t=881s) | **Fases de construcción y verificación de un sistema** | Se distinguen dos etapas: construir el sistema con buenos datos y buenas prácticas, y verificar sus riesgos antes del despliegue, con el ejemplo del sistema anticolisión de aeronaves que tardó ocho años en validarse. |
| [18:17](https://www.youtube.com/watch?v=IDvdyv_49-M&t=1097s) | **Eventos raros y testeo con agentes adversarios** | Se explica cómo testear sistemas tan seguros que sus fallas son muy raras, usando un agente de IA que manipula el entorno para descubrir modos de falla, y la diferencia con sistemas tradicionales basados en primeros principios. |
| [22:28](https://www.youtube.com/watch?v=IDvdyv_49-M&t=1348s) | **Verificación formal y pruebas matemáticas** | Se explica qué es la verificación formal, que demuestra matemáticamente propiedades de seguridad bajo ciertos supuestos, y por qué esos supuestos pueden romperse. |
| [24:33](https://www.youtube.com/watch?v=IDvdyv_49-M&t=1473s) | **Contenido del curso de cinco días** | Se presenta la motivación del curso frente a los tutoriales habituales, se define robustez y se resumen los contenidos de los primeros días: robustez, explicabilidad, detección de fallas y verificación. |
| [29:43](https://www.youtube.com/watch?v=IDvdyv_49-M&t=1783s) | **Cuantificación de incertidumbre y estrategias de respaldo** | Se explica cómo detectar situaciones nuevas y pasar a un fallback seguro, y por qué los modelos pueden ser muy confiados aun estando equivocados. |
| [31:47](https://www.youtube.com/watch?v=IDvdyv_49-M&t=1907s) | **Aplicabilidad a almacenes e industria** | Se discute si los principios sirven en entornos controlados como almacenes o maquinaria industrial, donde igual hay cambios de luz, estacionalidad y variaciones del entorno. |
| [34:23](https://www.youtube.com/watch?v=IDvdyv_49-M&t=2063s) | **Distribution shift, sensores y monitoreo en producción** | Se explica cómo elegir escenarios de prueba a partir de expertos y ejemplos de distribution shift, cómo pueden degradarse los sensores y por qué conviene monitorear el rendimiento y revalidar con datos nuevos. |
| [39:03](https://www.youtube.com/watch?v=IDvdyv_49-M&t=2343s) | **Futuro de la autonomía e IA generativa** | Anthony expresa esperanza en la IA para ampliar recursos y menciona riesgos de la IA generativa, como toxicidad, discriminación, copyright y misinformation a gran escala. |
| [41:06](https://www.youtube.com/watch?v=IDvdyv_49-M&t=2466s) | **Principios aplicados a LLMs como ChatGPT** | Se discute si las técnicas de robustez y verificación sirven para LLMs de propósito general, donde medir daños es más difícil, y por qué no conviene usarlos todavía en tareas críticas. |
| [43:09](https://www.youtube.com/watch?v=IDvdyv_49-M&t=2589s) | **Cierre y agradecimientos del encuentro** | Se cierra el encuentro agradeciendo a Anthony y a los participantes por su tiempo. |

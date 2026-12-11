# Stanford Seminar - Natural Language Processing for Production-Level Conversational Interfaces

**Videos sueltos de IA** · Clase 69 de 98 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=7GEq-QLAGbE)

## Resumen

Charla de Karthik Raghunathan y Sarah Shi (equipo WebEx Intelligence de Cisco) sobre cómo construir asistentes conversacionales de nivel productivo para entornos empresariales. Recorre el contexto del producto WebEx Assistant y después el pipeline de NLU (dominio, intent, entidades, resolución de entidades), las particularidades del ASR, la recolección de datos con crowdsourcing y la mejora continua con active learning.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Asistente conversacional empresarial (WebEx Assistant), Pipeline de NLU por componentes, Clasificación de dominio e intent, Reconocimiento de entidades (NER), Resolución de entidades y robustez a errores de ASR, Features fonéticas (Double Metaphone, Graphemes-to-phoneme), N-best list de ASR, Crowdsourcing y validación de etiquetas, Active learning, Dialog manager y question answering, Mejora continua con logs de usuarios

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7GEq-QLAGbE) | **Presentación del equipo y estructura de la charla** | Los ponentes se presentan, ubican a WebEx Intelligence dentro de Cisco y anticipan que la charla tendrá una parte de contexto y otra técnica sobre NLU. |
| [02:53](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=173s) | **WebEx y el negocio de colaboración de Cisco** | Se describe el portfolio de productos de colaboración de Cisco y cómo la IA puede mejorar reuniones antes, durante y después de las mismas. |
| [06:30](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=390s) | **Visión por computadora en salas de reunión** | Se muestran casos de detección y reconocimiento facial, encuadre inteligente y triangulación de audio para identificar al hablante activo. |
| [09:15](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=555s) | **Supresión de ruido con redes neuronales supervisadas** | Un clasificador entrenado con deep neural networks distingue voz humana de ruidos como teclados o ladridos para silenciar o alertar al usuario. |
| [10:17](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=617s) | **Auge de las interfaces conversacionales en el trabajo** | Se argumenta que la voz crece en búsquedas y dispositivos del hogar, pero el ámbito laboral quedó afuera, motivando el WebEx Assistant. |
| [13:29](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=809s) | **Demo del flujo de uso del WebEx Assistant** | Se recorre un ejemplo de llamada a un colega con wake phrase, resultados paginados y selección por nombre u opción, con ranking personalizado. |
| [16:37](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=997s) | **Desafíos de los asistentes conversacionales actuales** | Se explican las limitaciones de los chatbots frente a jerga, salidas del guion y acentos, y la decisión de enfocarse en inglés por ahora. |
| [19:15](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=1155s) | **Brecha entre papers académicos y producción** | Se explica por qué los avances académicos no alcanzan directamente: resuelven componentes aislados, usan datasets grandes y estandarizados, y sufren errores en cadena. |
| [21:18](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=1278s) | **Metodología, selección de caso de uso y metadatos** | Se propone una metodología en tres etapas y se detalla qué datos de dominio reunir: vocabulario específico, bases de conocimiento y APIs en vivo. |
| [24:57](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=1497s) | **Datos conversacionales y etiquetado con crowdsourcing** | Se describe cómo obtener frases de usuarios y sus etiquetas vía Mechanical Turk, controlando la calidad con acuerdo entre anotadores. |
| [27:43](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=1663s) | **Arquitectura por componentes del asistente** | Se presenta el pipeline completo: ASR, NLU (dominio, intent, entidades), question answering, dialog manager y text-to-speech. |
| [29:21](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=1761s) | **ASR: modelos acústicos, fonéticos y de lenguaje** | Se explica la cadena de reconocimiento de voz, la decisión de usar ASR de terceros y el aumento del word error rate en acentos y nombres propios. |
| [30:55](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=1855s) | **Clasificación de dominio e intent** | Se muestra cómo clasificar la consulta en dominio y luego en intent con modelos clásicos o redes neuronales, con un ejemplo de agendar reunión. |
| [34:32](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=2072s) | **Reconocimiento de entidades como sequence tagging** | Se describe la extracción de entidades (personas, departamentos, horarios, salas) con modelos como MEMM, CRF o LSTM y sus features. |
| [36:05](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=2165s) | **Diseño de dominios, intents y dominios no soportados** | Se discute quién define la taxonomía, cómo detectar lo que falta con logs y cómo tratar errores de dominio y consultas fuera de alcance. |
| [40:11](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=2411s) | **Vocabulario controlado y supervisión humana** | Se comenta cómo acotar el vocabulario según el caso de uso, la personalización del reconocimiento y por qué todavía hay revisión humana en producción. |
| [44:56](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=2696s) | **Clasificación de roles y semantic parsing superficial** | Se asignan roles a entidades según el contexto (hora de inicio o fin, origen o destino) como un parseo semántico simplificado. |
| [47:08](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=2828s) | **Corrección de errores y precisión por dominio** | Se explica cómo el usuario corrige malinterpretaciones vía el dialog manager y qué precisiones se alcanzan según el tipo de intent. |
| [49:15](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=2955s) | **Resolución de entidades: concepto y objetivo** | Se define la resolución como mapear la mención del usuario a su forma canónica (por ejemplo, SF a San Francisco o un nombre a un ID). |
| [51:28](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=3088s) | **Features textuales y fonéticas para resolver entidades** | Se usan fuzzy matching con n-gramas, sinónimos semánticos, Double Metaphone y modelos grapheme-to-phoneme para tolerar errores de ASR. |
| [56:04](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=3364s) | **Personalización y resultados de la resolución** | Se muestra cómo el historial y la jerarquía organizacional mejoran el recall de la resolución en un dataset muy ruidoso. |
| [58:11](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=3491s) | **Language parser: agrupación de entidades relacionadas** | Se agrupan entidades con su modificador (como 'extra cheese' con la pizza o 'two' con 'muffins') y se combina con el role classifier. |
| [1:00:16](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=3616s) | **Question answering, dialog manager y capa de aplicación** | Se describe cómo se consulta la base de conocimiento, se construye la llamada a la API, se genera la respuesta y cómo se conecta todo con la capa de aplicación y el TTS. |
| [1:01:55](https://www.youtube.com/watch?v=7GEq-QLAGbE&t=3715s) | **Mejora continua: active learning y pipeline semi-automatizado** | Se explica cómo elegir qué logs anotar por incertidumbre del modelo, validar etiquetas con crowdsourcing y actualizar el conjunto de test con muestras aleatorias. |

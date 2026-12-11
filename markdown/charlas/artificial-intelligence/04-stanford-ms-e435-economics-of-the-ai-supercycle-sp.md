# Stanford MS&E435 Economics of the AI Supercycle | Spring 2026 | The GPU Economy

**Artificial Intelligence** · Clase 4 de 58 · 56 min · [Ver en YouTube](https://www.youtube.com/watch?v=BBl8bNJP6ds)

## Resumen

Clase de Stanford sobre la economía de la inferencia en IA, con Brad Gerstner (Altimeter) y Sunny Mudra (Groq, ahora parte de Nvidia). Analizan por qué el costo marginal de servir IA no es cercano a cero como en el software, cómo bajó el costo por token, la integración entre Groq y Nvidia y si el auge de la IA es sostenible.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** inferencia (inference), costo marginal de distribución, tokens por unidad de inteligencia, FLOPs por token, arquitectura data flow y compilador determinístico, SRAM vs HBM, prefill y decode, NVLink Fusion, razonamiento en tiempo de inferencia, agentes y harnesses, márgenes brutos de los labs, deflación tecnológica y ley de Moore, disposición a pagar por inteligencia, burbuja de IA

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=BBl8bNJP6ds) | **Premisa: por qué el costo marginal de la IA no es cero** | Se plantea que el software tuvo costo de distribución casi nulo, pero cada usuario de apps de IA consume mucho cómputo, y se presenta el formato de la sesión. |
| [00:40](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=40s) | **Presentación de oradores e Invest America** | Se presenta a Brad Gerstner, su trayectoria en inversiones y la iniciativa Invest America, una cuenta de inversión federal para cada recién nacido. |
| [05:24](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=324s) | **PBI per cápita, tecnología y economía de la IA** | Gerstner muestra la historia del PBI per cápita, el peso creciente de la tecnología en el PBI global y por qué las empresas tech crecen más en ganancias por acción. |
| [08:34](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=514s) | **Origen de Groq y del TPU de Google** | Sunny Mudra cuenta cómo Jonathan Ross, creador del TPU en Google, fundó Groq para llevar a todo el mundo un chip de inferencia más eficiente. |
| [10:40](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=640s) | **Arquitectura determinística y costo en FLOPs por token** | Se explica la arquitectura data flow con compilador determinístico y que el cómputo por token crece con el tamaño del modelo y el largo de contexto. |
| [12:14](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=734s) | **Del preentrenamiento al razonamiento en inferencia** | Jensen Huang describe el paso del preentrenamiento al razonamiento en tiempo de inferencia, y los equipos discuten cómo eso cambió las necesidades de cómputo y la estrategia de Groq hacia la nube y las APIs. |
| [15:19](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=919s) | **Integración Groq-Nvidia: prefill, decode y NVLink Fusion** | Se explica cómo separar prefill y decode, y cómo desagregar el decode entre funciones intensivas en cómputo y en ancho de banda de memoria, conectando chips Groq con GPUs Nvidia vía NVLink Fusion. |
| [18:24](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=1104s) | **Cierre del acuerdo con Nvidia en 30 días** | Gerstner y Mudra relatan cómo un correo entre competidores llevó a un prototipo compartido, a un acuerdo de inversión de unos 20 mil millones de dólares y a compatibilidad de culturas de ingeniería. |
| [22:02](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=1322s) | **Caída del costo de inferencia y sus palancas** | Se muestra que el costo de inferencia bajó entre 90% y 99%, y se analizan los factores: cadena de suministro, litografía, chips más grandes, innovación en software y crecimiento del tamaño de los modelos. |
| [25:38](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=1538s) | **Márgenes, ingresos de Anthropic y debate de burbuja** | Se explica por qué OpenAI y Anthropic tenían márgenes brutos negativos y ahora positivos, y cómo el crecimiento de ingresos de Anthropic responde a la pregunta de si la inversión en cómputo es una burbuja. |
| [31:23](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=1883s) | **Harnesses y agentes en el trabajo diario** | Mudra describe cómo los harnesses alrededor de los modelos, como Claude Code y asistentes internos en Nvidia, multiplican el consumo de tokens al trabajar en segundo plano y de forma continua. |
| [34:59](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=2099s) | **Pipeline de modelos y el desafío de 100x de Jensen** | Se discuten los próximos modelos entrenados en hardware Blackwell y Rubin, el reto de Jensen de mejorar 100x cada componente y el uso de IA para diseñar chips. |
| [38:03](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=2283s) | **Fin del exponencial, distribución y contrato social** | Gerstner sostiene que los líderes del sector perciben que se acerca el fin del exponencial, y que el reto será la distribución de la riqueza, lo que lleva a defender Invest America y un nuevo contrato social. |
| [41:10](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=2470s) | **Preguntas sobre empleo y ventaja humana** | Gerstner responde sobre el futuro del trabajo: la IA democratiza servicios como tutorías y medicina, y la ventaja humana pasa a ser EQ, liderazgo y redes frente a un IQ commoditizado. |
| [44:45](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=2685s) | **IA en el dispositivo, Apple y limitaciones de batería** | Se debate la estrategia de Apple con modelos locales y privacidad, y se señala que un modelo de 8 mil millones de parámetros puede agotar la batería de un iPhone en unos 30 minutos. |
| [47:53](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=2873s) | **Hype de los CEOs, riesgos y sandbox de Mythos** | Gerstner discute si los CEOs exageran los riesgos, por qué Anthropic aisló Mythos en un sandbox y cómo el consorcio Project Glasswing busca corregir vulnerabilidades antes de un lanzamiento público. |
| [50:58](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=3058s) | **Costo de entrenamiento vs inferencia y reconversión de clusters** | Se explica que el hardware usado para entrenar se reutiliza para inferencia y que las innovaciones de modelos grandes reducen costos, aunque el cómputo total siga creciendo. |
| [52:31](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=3151s) | **Modelo económico y posición competitiva de Nvidia** | Gerstner analiza la valuación de Nvidia, su crecimiento, la competencia de TPU, Trainium y Cerebras, y por qué sostiene que la demanda de cómputo sigue superando la oferta. |
| [55:40](https://www.youtube.com/watch?v=BBl8bNJP6ds&t=3340s) | **Cierre de la sesión y preguntas posteriores** | Se agradece a los oradores, se anuncia que habrá preguntas adicionales fuera de la sesión y se cierra el encuentro. |

# Stanford CS547 HCI Seminar | Spring 2026 | Just-in-Time Objectives for Specialized AI Interactions

**Videos sueltos de IA** · Clase 8 de 98 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=ylELycbIbfg)

## Resumen

Hilary Ferrel... no, la charla presenta las "just-in-time (JIT) objectives", una forma de inducir automáticamente, en el momento de la interacción, qué objetivo específico persigue el usuario para que los sistemas de IA dejen de dar respuestas genéricas (los "sporks"). La autora muestra cómo aplicar esta idea a asistentes de LLM, a herramientas de análisis de texto como LOOM y a feeds de redes sociales para reducir la animosidad partidaria, y cierra con una visión de IA de propiedad del usuario.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** just-in-time objectives, sporks (respuestas genéricas de IA), objetivos inducidos por observación de la interacción, arquitectura generador-evaluador steerable, fine-tuning con pocos ejemplos (Ditto), concept induction y LOOM, operadores distill, cluster, synthesize, score y seed, objective functions societales, animosidad partidaria, re-ranking de feeds con LLM, IA de propiedad del usuario

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ylELycbIbfg) | **El problema de los sporks en la interacción con IA** | Se plantea que un LLM cumple muchos roles a la vez con una interfaz idéntica, lo que produce resultados genéricos. |
| [02:17](https://www.youtube.com/watch?v=ylELycbIbfg&t=137s) | **Por qué existen los sporks: supuestos del entrenamiento** | Se explica que el preentrenamiento y el post-training apuntan a múltiples objetivos y valores, lo que empuja a respuestas genéricas. |
| [03:22](https://www.youtube.com/watch?v=ylELycbIbfg&t=202s) | **Just-in-time objectives: idea y desafíos centrales** | Se propone definir objetivos en tiempo de interacción y se listan los dos desafíos: decidir qué objetivo perseguir y cómo incorporarlo al sistema. |
| [06:30](https://www.youtube.com/watch?v=ylELycbIbfg&t=390s) | **Inducir objetivos observando al usuario en pantalla** | A partir de capturas de pantalla se infieren objetivos concretos y se muestran ejemplos de herramientas generadas en Figma y en diagramas. |
| [09:05](https://www.youtube.com/watch?v=ylELycbIbfg&t=545s) | **Precisión de los objetivos inducidos y experimento con participantes** | Con más de 200 participantes se evalúa si los objetivos inducidos son precisos y cuánto los eligen frente a alternativas. |
| [11:40](https://www.youtube.com/watch?v=ylELycbIbfg&t=700s) | **Arquitectura generador-evaluador dirigida por objetivos** | Se muestra cómo un objetivo JIT reemplaza el prompt del usuario y se agrega a los generadores y evaluadores existentes. |
| [13:44](https://www.youtube.com/watch?v=ylELycbIbfg&t=824s) | **Fine-tuning con pocos ejemplos: proyecto Ditto** | Se presenta un método para ajustar un modelo a un estilo de usuario con unos cinco textos de muestra. |
| [15:17](https://www.youtube.com/watch?v=ylELycbIbfg&t=917s) | **Generadores y evaluadores JIT: preferencias de usuarios** | Los outputs JIT se prefieren en cerca del 70% de los casos y los evaluadores JIT mejoran la selección de candidatos. |
| [16:51](https://www.youtube.com/watch?v=ylELycbIbfg&t=1011s) | **Poppins: generación de UI bajo demanda en el navegador** | Se demuestra una extensión que induce un objetivo, sugiere herramientas y genera código interactivo sin que el usuario escriba prompts. |
| [17:55](https://www.youtube.com/watch?v=ylELycbIbfg&t=1075s) | **Estudio en laboratorio con 17 participantes** | Se evalúan tareas reales de escritura y se reportan calidad superior frente a un chatbot base y menor esfuerzo del usuario. |
| [19:29](https://www.youtube.com/watch?v=ylELycbIbfg&t=1169s) | **Cambios en los procesos del usuario y agentes de largo plazo** | Se comenta que los usuarios aumentan sus capacidades y se extiende la idea a agentes que infieren motivaciones de largo plazo. |
| [21:04](https://www.youtube.com/watch?v=ylELycbIbfg&t=1264s) | **Topic modeling y concept induction para analistas** | Se critican los tópicos genéricos de los topic models y se propone concept induction con conceptos en lenguaje natural definidos por criterios de inclusión. |
| [22:07](https://www.youtube.com/watch?v=ylELycbIbfg&t=1327s) | **Operadores de LOOM: distill, cluster, synthesize y score** | Se explica cómo LOOM extrae puntos clave, los agrupa con embeddings y HDBSCAN, sintetiza conceptos y verifica su aparición en los documentos. |
| [24:42](https://www.youtube.com/watch?v=ylELycbIbfg&t=1482s) | **Operador seed y herramienta de análisis con conceptos steerables** | El operador seed permite guiar cada paso con un término, y se muestra un caso de análisis de posteos políticos. |
| [26:14](https://www.youtube.com/watch?v=ylELycbIbfg&t=1574s) | **Comparación con métodos existentes y usos en investigación** | Se comparan los conceptos de LOOM con keywords y LLM directo, y se mencionan trabajos publicados con la herramienta. |
| [27:49](https://www.youtube.com/watch?v=ylELycbIbfg&t=1669s) | **Redes sociales, democracia y el objetivo de engagement** | Se argumenta que el engagement no captura daños a la democracia como la animosidad partidaria. |
| [29:53](https://www.youtube.com/watch?v=ylELycbIbfg&t=1793s) | **Constructos de ciencias sociales como objetivos de IA** | Se usa el constructo de actitudes antidemocráticas y animosidad partidaria, con sus dimensiones y codebooks, como base para objetivos de IA. |
| [31:25](https://www.youtube.com/watch?v=ylELycbIbfg&t=1885s) | **Pipeline de re-ranking de feeds con LLM** | Un LLM puntúa cada variable del constructo para cada post y luego reordena el feed según el puntaje total. |
| [32:27](https://www.youtube.com/watch?v=ylELycbIbfg&t=1947s) | **Experimentos de reducción de animosidad en feeds** | Se comparan feeds por engagement con feeds re-rankeados manual y algorítmicamente, y ambos reducen la animosidad en demócratas y republicanos. |
| [33:58](https://www.youtube.com/watch?v=ylELycbIbfg&t=2038s) | **Validación en el mundo real y escalado de la intervención** | Se mencionan estudios de campo con extensión de navegador que confirman el efecto y la extensión a más valores. |
| [35:30](https://www.youtube.com/watch?v=ylELycbIbfg&t=2130s) | **Visión: IA de propiedad del usuario y observatorio de interacciones** | Se propone una IA que muestra solo la herramienta necesaria y un observatorio que agrupe objetivos de usuarios para guiar la investigación. |
| [38:36](https://www.youtube.com/watch?v=ylELycbIbfg&t=2316s) | **Gobernanza, fine-tuning local y objetivos colectivos** | Se plantea que los usuarios necesitan infraestructura para poseer y gobernar sus modelos, con jurados ciudadanos para metas sociales. |
| [41:08](https://www.youtube.com/watch?v=ylELycbIbfg&t=2468s) | **Cierre y primera pregunta sobre contextos adversariales** | Se resume la propuesta y se responde sobre la fidelidad de la interfaz para decisiones humanas en contextos como seguridad o derecho. |
| [44:14](https://www.youtube.com/watch?v=ylELycbIbfg&t=2654s) | **Preguntas sobre la recolección de tareas y el re-ranking algorítmico** | Se aclara que los participantes no fueron instruidos sobre IA y se discute por qué el ranking algorítmico rindió algo mejor. |
| [46:50](https://www.youtube.com/watch?v=ylELycbIbfg&t=2810s) | **Pregunta sobre la homogeneización a nivel de grupos** | Se discute el riesgo de que los JIT objectives induzcan sesgos y la necesidad de que los usuarios controlen el proceso de inducción. |

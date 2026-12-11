# How to Prompt AI Well: Trust, Evidence & Context Rot

**CS193T — Thinking with AI (Otoño 2026)** · Clase 6 de 7 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=Qhf1mp74tbk)

## Resumen

Clase 2 de CS193T sobre habilidades centrales de prompting en chat interactivo: cómo escribir prompts directos y detallados, cómo promover confianza pidiendo evidencia y observabilidad, y cómo manejar el context window (context rot, primacy/recency bias). Cierra con gestión de recursos y con la importancia de mantener la propia voz y no perder habilidades por delegar todo en la IA.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** system prompt, grounding, patrón interview me, prompt post-mortem, observabilidad, chain of thought, reasoning models, context rot, primacy y recency bias, lost in the middle, evidencia vs. afirmaciones, autoevaluación del LLM sobre sus propias predicciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Qhf1mp74tbk) | **Introducción, logística y metáfora del Gato Cheshire** | Se presenta el plan de la clase (chat interactivo vs. agentes más adelante), las herramientas de la semana y la idea de saber a dónde querés llegar antes de promptear. |
| [04:54](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=294s) | **¿Qué estilo de escritura usar al promptear?** | No hace falta un estilo formal o computacional: la herramienta debe adaptarse al humano, aunque conviene ser directo y detallado. |
| [07:31](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=451s) | **System prompt y transparencia** | Se muestra el system prompt de Claude como ejemplo de instrucciones directas y se explica que vive en el context window junto al prompt del usuario. |
| [11:14](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=674s) | **Asignar roles y grounding con tus textos** | Nombrar un rol cambia la voz pero no agrega conocimiento; dar ejemplos propios (grounding) captura patrones de estilo y reduce hallucinations sin eliminarlas. |
| [16:46](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=1006s) | **Delegar como un buen manager** | Se trata a la IA como un pasante inteligente y se detalla quién, qué, cuándo, dónde, cómo y por qué, con criterios de aceptación claros. |
| [22:09](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=1329s) | **Patrón interview me y prompt post-mortem** | Dejar que la IA te entreviste, pedirle preguntas aclaratorias y destilar al final un prompt standalone para reproducir el resultado a la primera. |
| [26:52](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=1612s) | **Impacto ambiental de los tokens** | Menos intentos significan menos tokens; se discute si el consumo individual importa y cómo la inferencia ya domina el cómputo total. |
| [31:48](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=1908s) | **Preguntas que el LLM no puede responder** | El modelo no tiene acceso a sus activaciones previas, así que pedirle confianza o si hubo sesgo sobre su respuesta anterior genera texto plausible pero no confiable. |
| [36:40](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=2200s) | **Pedir evidencia, no afirmaciones** | Verificar citas y textos de quotes, abriendo cada fuente, porque el modelo puede inventar especificidad o alterar palabras. |
| [40:22](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=2422s) | **Observabilidad: sacar el proceso al chat** | Se muestran ejemplos (contar estudiantes en un PDF, resumir el scope of work antes de continuar) para hacer visible lo que ocurre y poder intervenir. |
| [46:21](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=2781s) | **Reasoning models y chain of thought** | Los modelos de razonamiento iteran internamente antes de responder; se comparan cómo Claude y Gemini muestran ese razonamiento y su costo en tokens. |
| [53:49](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=3229s) | **Gestión del contexto: nuevo tema, nuevo chat** | Mezclar temas en un chat largo diluye el foco y gasta tokens; conviene abrir un chat nuevo por tema. |
| [57:35](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=3455s) | **Mismo tema: context rot y sesgos de posición** | Contextos largos generan context rot y fijaciones raras, y los modelos sufren primacy bias, recency bias y lost in the middle, por lo que lo importante va al inicio o al final. |
| [1:04:35](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=3875s) | **Gestión de recursos y herramientas adecuadas** | Elegir modelo y esfuerzo según la tarea, evitar inputs voluminosos como imágenes de texto y usar calculadora o Ctrl-F cuando no hace falta un LLM. |
| [1:08:27](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=4107s) | **Mantener tu propia voz** | Si no imponés tu perspectiva, el modelo converge al promedio de sus datos de entrenamiento; hay que saber qué querés y no delegar tu criterio. |
| [1:10:40](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=4240s) | **Proteger tus habilidades de la atrofia** | Se propone documentar lo que la IA hizo para poder repetirlo vos, con la cita de Andor sobre depender de tecnología ajena. |
| [1:14:27](https://www.youtube.com/watch?v=Qhf1mp74tbk&t=4467s) | **Preguntas de reflexión y alarmas externas** | Se plantea qué habilidad querés mantener afilada y qué mecanismo externo te avisaría cuando se esté debilitando sin que lo notes. |

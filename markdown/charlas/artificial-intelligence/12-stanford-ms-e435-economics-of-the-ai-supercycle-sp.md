# Stanford MS&E435 Economics of the AI Supercycle | Spring 2026 | Applications, Applied AI

**Artificial Intelligence** · Clase 12 de 58 · 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=Qh7Oxvo5sJI)

## Resumen

Tuhin, CEO de Baseten, conversa sobre su empresa de infraestructura de inferencia para IA: por qué clientes como Whisper Flow o Abridge eligen modelos open source post-entrenados en lugar de modelos frontier, y cómo se enfrenta la escasez de cómputo y la gestión de GPUs. También discuten el futuro del open source en EE.UU. frente a China, la estrategia de rentar vs. poseer data centers y el hardware heterogéneo.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Inferencia (inference), Post-training de modelos open source, Modelos frontier vs. open source, Escasez de cómputo (GPUs), Rentar vs. poseer infraestructura, Multicloud y fungibilidad de GPUs, Prefill y decode, CUDA y ecosistema Nvidia, Función de utilidad en post-training, Costo por token vs. costo por hora de GPU, Data centers modulares, Hardware heterogéneo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Qh7Oxvo5sJI) | **Presentación de Tuhin y Baseten** | Se presenta al CEO de Baseten, su trayectoria desde finanzas hasta machine learning y early stage tech, y la fundación de la empresa. |
| [03:24](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=204s) | **Clientes de Baseten y casos de uso** | Se describen clientes como Whisper Flow y Abridge, qué modelos corren en la plataforma y qué optimizaciones de latencia y confiabilidad aportan. |
| [06:29](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=389s) | **Por qué elegir Baseten frente a los clouds** | Se argumenta que los clientes prefieren Baseten por performance, confiabilidad multicloud y la plataforma de desarrollo, frente a AWS, GCP o Azure. |
| [08:34](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=514s) | **Frontier vs. modelos open source post-entrenados** | Se explica por qué las empresas quieren ser dueñas de su inteligencia: el open source va unos 90 días atrás y es 70-90% más barato, con la defensa de sus flujos de datos propios. |
| [12:13](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=733s) | **Escala, costos y márgenes de empresas de IA** | Se analiza cómo el volumen de tokens vuelve existencial el paso a modelos propios para lograr rentabilidad y márgenes brutos. |
| [14:18](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=858s) | **Modelo de negocio y pricing de Baseten** | Se explica que hoy se vende cómputo por hora y que se avanza hacia precios basados en tokens o en flujos de post-training. |
| [15:51](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=951s) | **Flujo de post-training de punta a punta** | Se describe cómo el cliente define la función de utilidad, aporta datos, elige un modelo base como Kimi K2.5 y recibe un modelo especializado servido en inferencia. |
| [18:28](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=1108s) | **Seguridad de datos y confianza del cliente** | Se discute cómo los clientes confían sus datos a la plataforma y las medidas internas para evitar fugas entre competidores. |
| [19:29](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=1169s) | **Open source: China vs. EE.UU. y seguridad nacional** | Se debate por qué los mejores modelos open source vienen de China, el rol de Meta y Google, y la necesidad estratégica de que EE.UU. tenga modelos abiertos competitivos. |
| [23:08](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=1388s) | **Lectura del post de Anthropic sobre China** | Se comenta el post de Anthropic sobre la relación con China, sus escenarios de liderazgo o carrera pareja, y sus posibles sesgos de incentivo. |
| [25:47](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=1547s) | **Hardware heterogéneo: Nvidia, TPU, Trainium** | Se repasa el ecosistema de chips alternativos y por qué Nvidia domina por su cadena de suministro y el ecosistema CUDA. |
| [29:57](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=1797s) | **Abstracción de GPUs entre clouds** | Se explica cómo Baseten combina GPUs de 18-20 clouds en 87 clusters para hacerlas intercambiables, y cómo eso sostiene la estrategia de acceso al cómputo. |
| [32:31](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=1951s) | **Rentar vs. poseer data centers** | Se analiza por qué Baseten hoy renta, cuáles son los costos de la escasez, la proyección de 150.000 B200 y el ahorro de unos 30% al poseer infraestructura. |
| [37:08](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=2228s) | **Escasez de cómputo y demanda de inferencia** | Se discute cuándo se normalizará la escasez de GPUs, comparándola con una fila en JFK, y cómo la demanda global de inferencia sigue creciendo. |
| [41:20](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=2480s) | **Oportunidades de negocio y consejos para estudiantes** | Se mencionan ideas como data centers modulares y energía, y se da consejo a estudiantes sobre qué estudiar en un escenario cambiante. |
| [43:22](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=2602s) | **Preguntas del público: mercado de cómputo y open source** | Se debate el mercado de compra de cómputo, el riesgo de que la inferencia sea el último mercado y la falta de financiamiento público al open source. |
| [46:28](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=2788s) | **Motivación de OpenAI y data centers modulares** | Se analiza por qué OpenAI no libera modelos rezagados y se compara un data center modular con una máquina virtual como capas distintas de abstracción. |
| [48:34](https://www.youtube.com/watch?v=Qh7Oxvo5sJI&t=2914s) | **Cambios rápidos en la pila de software y arquitectura** | Se comenta cómo kernels, disaggregación y nuevas arquitecturas vuelven todo cambiante, y se cierra la sesión. |

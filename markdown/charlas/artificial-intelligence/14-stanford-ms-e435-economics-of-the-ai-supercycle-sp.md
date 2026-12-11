# Stanford MS&E435 Economics of the AI Supercycle | Spring 2026 | Infrastructure, Capstone Case

**Artificial Intelligence** · Clase 14 de 58 · 46 min · [Ver en YouTube](https://www.youtube.com/watch?v=4k53z3Ysjg0)

## Resumen

Charla con Sachin Katti, responsable de compute industrial en OpenAI, sobre la infraestructura necesaria para escalar la IA: cadena de suministro de chips, energía, latencia y el paso de modelos de chat a agentes. También se discute qué capas del stack concentran el valor y cuáles son los cuellos de botella más críticos.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Compute a escala de gigawatt, Cadena de suministro de chips, Scaling laws, Inference vs training, Prefill y time to first token, Agentes y grafos de cómputo acíclicos, Heterogeneidad de hardware, Cerebras y inferencia rápida, Cuello de botella de fabs y ASML, Impacto en la red eléctrica, Diseño de chips asistido por IA, Open-weight vs modelos de frontera

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4k53z3Ysjg0) | **Presentación del invitado y su trayectoria** | Se presenta a Sachin Katti, su paso por Intel como CTO y su rol actual de compute industrial en OpenAI, junto con la recuperación de Intel como empresa de IA. |
| [02:48](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=168s) | **Compute de OpenAI y correlación con ingresos** | Se analiza el gráfico de capacidad de compute de OpenAI, que crece en paralelo con los ingresos, y se explica por qué el ingreso es un indicador rezagado del compute disponible y su utilización. |
| [05:56](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=356s) | **Reparto entre training e inference** | Se explica cómo las scaling laws ahora abarcan todo el ciclo de vida del compute (preentrenamiento, RL, datos sintéticos y productos), con la inferencia ya como carga mayoritaria. |
| [08:32](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=512s) | **Costo por token y principios de la empresa** | Se plantean las tres palancas para abaratar y mejorar los tokens: mejor hardware y software, modelos más capaces y harness que reduce la cantidad de tokens por tarea. |
| [09:02](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=542s) | **Desafíos operativos de construir compute a escala** | Se describe el trabajo de conseguir toda la cadena (chips, memoria, red, energía, refrigeración, terrenos) y de hacer que el sistema funcione de forma estable tras firmar contratos. |
| [11:37](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=697s) | **Impacto social de las decisiones de infraestructura** | Se analizan las consecuencias de los data centers gigawatt sobre la red eléctrica, la desconexión de fábricas de memoria y chips, y la posible visión de una GPU por persona. |
| [15:45](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=945s) | **Ventaja de compute y acceso generoso a usuarios** | Se explica cómo tener más compute permite ofrecer límites de tokens más generosos y distribuir la inteligencia a escala, no solo entrenarla. |
| [17:19](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=1039s) | **De chatbots a agentes que cierran el loop** | Se distingue la inferencia pasiva de los chatbots de los agentes que prueban, iteran y usan herramientas, lo que vuelve el grafo de cómputo mucho más complejo. |
| [21:27](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=1287s) | **Heterogeneidad de hardware para cargas agénticas** | Se argumenta que la experiencia de flujo del usuario exige combinar GPUs, CPUs y aceleradores especializados como Cerebras o hardware de contexto largo, asignando cada parte del grafo al compute adecuado. |
| [25:05](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=1505s) | **Mercado de chips: Nvidia, Trainium y TSMC** | Se comenta el peso de Nvidia frente a los chips propios de los hyperscalers y cómo TSMC reparte obleas entre clientes, lo que obliga a usar varios tipos de chips. |
| [27:41](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=1661s) | **Clusters concentrados vs inferencia distribuida** | Se explica por qué, por ahora, conviene concentrar la inferencia en clusters grandes en lugar de distribuir mini clusters cerca del usuario, por costos de construcción y de mano de obra. |
| [30:16](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=1816s) | **Latencia y prefill en la respuesta del modelo** | Se desglosa la latencia de una consulta: el prefill de cientos de miles de tokens de contexto domina el time to first token, y mejorar una capa expuso ineficiencias en el resto del stack. |
| [33:19](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=1999s) | **Jerarquía de memoria y diseño de chips con IA** | Se comenta que los sistemas de IA son todavía simples y que los modelos más nuevos empiezan a diseñar el siguiente chip y su software, acortando el ciclo de diseño de 3 años. |
| [36:27](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=2187s) | **Dónde se captura el valor en el stack de IA** | Se compara con la revolución móvil para sostener que hoy el valor está en la capa de infraestructura, pero que con el tiempo migrará a plataformas y aplicaciones. |
| [37:59](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=2279s) | **Apuestas long y short sobre startups** | Se mencionan como apuesta long las capas bajas de infraestructura en EE.UU. y como short los wrappers de modelos y las aplicaciones como interfaz final, junto con la predicción de Nvidia como primera empresa en 10 billones. |
| [41:11](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=2471s) | **Cuello de botella: capacidad de fabs y ASML** | Se identifica como principal limitación la capacidad concentrada de fabricación de lógica y memoria, con TSMC, Samsung, Intel, Micron y SK Hynix, y en última instancia ASML. |
| [42:15](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=2535s) | **Preguntas del público sobre la próxima frontera** | Se responde que a corto plazo la mejora vendrá del software de orquestación y de modelos más eficientes en tokens, y a mediano plazo de nuevas arquitecturas de memoria alrededor del compute. |
| [43:17](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=2597s) | **Stargate y el tiempo hasta tener compute** | Se explica que un gigawatt implica unos 70.000 millones de dólares de inversión y medio millón de GPUs, por lo que la métrica clave es el time to compute y no solo la cantidad. |
| [44:53](https://www.youtube.com/watch?v=4k53z3Ysjg0&t=2693s) | **Modelos open-weight frente a la frontera** | Se sostiene que los modelos open-weight recortan la brecha con destilación, pero que la frontera seguirá requiriendo órdenes de magnitud más de compute y que una ventaja de seis meses es enorme; el video cierra con el saludo final. |

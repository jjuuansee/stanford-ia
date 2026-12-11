# Stanford CS153 Frontier Systems | The Discipline of Delivering Value per Gigawatt

**Artificial Intelligence** · Clase 16 de 58 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=VeTqsCpcDgg)

## Resumen

Amin Vahdat, responsable de la infraestructura interna de Google, habla sobre cómo se mide el valor que entrega la infraestructura de IA, no solo la cantidad de gigawatts. Explica los problemas de confiabilidad, balance de sistema, compras y energía, y cómo las TPUs y las redes ópticas intentan resolverlos. La charla también incluye preguntas del público sobre carrera, competencia, sociedad y el impacto de los datacenters en las comunidades.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** gigawatt de capacidad, MFU (model FLOPs utilization), goodput, confiabilidad 99.9% vs 99.999%, redundancia 2N de energía, entrenamiento síncrono y all-reduce, system balance, ley de Amdahl, lead time de infraestructura, TPUs especializadas (8i y 8T), optical circuit switches y topología torus, demand response, PUE (power usage efficiency), bitter lesson

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VeTqsCpcDgg) | **Presentación de Amin Vahdat y contexto del curso** | El moderador presenta a Amin Vahdat como responsable de la infraestructura interna de Google y destaca la importancia de su aporte para las TPUs que hacen posible Gemini. |
| [02:16](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=136s) | **Escala de cómputo de Google y costo por gigawatt** | Se discute cuánta capacidad tiene Google, que el costo de un gigawatt ronda los 40 000 millones de dólares y que la utilización de clusters de otras empresas es baja. |
| [03:49](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=229s) | **Valor entregado por dólar y métricas de negocio** | Vahdat sostiene que la métrica útil no es cuántos gigawatts se tienen sino cuánto valor se entrega por dólar, y propone medir inteligencia por dólar o usuarios activos diarios por gigawatt. |
| [09:59](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=599s) | **Confiabilidad y sobreaprovisionamiento eléctrico** | Se explica que pasar de 99.9% a 99.999% de disponibilidad es muy costoso, porque exige redundancia 2N que deja la mitad de la energía sin usar. |
| [12:02](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=722s) | **Clientes que priorizan acceso sobre confiabilidad** | Los laboratorios de frontera aceptan días de caída al año a cambio de más capacidad, porque el entrenamiento es sincrónico y la falla de un nodo detiene todo el cómputo. |
| [14:05](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=845s) | **System balance, ley de Amdahl y utilización de MFU** | Vahdat explica que escalar flops es fácil pero el balance con memoria, almacenamiento y red es lo difícil, y que la baja MFU viene de esa falta de equilibrio. |
| [19:50](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=1190s) | **Compras, lead time y permisos de energía** | Se describe que un gigawatt nuevo tarda entre dos y tres años en concretarse por terrenos, permisos, contratos con utilities y compra de chips. |
| [24:26](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=1466s) | **Red eléctrica y capacidad varada de 100 MW** | Se analiza por qué la red no alcanza para demanda de gran escala y cómo los sitios chicos de 100 MW quedan sin usar, con el cambio de demanda hacia serving. |
| [25:28](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=1528s) | **Consejos a estudiantes y preguntas de la clase** | Vahdat recomienda elegir el problema que más apasiona, porque predecir el futuro es muy difícil, y comenta la calidad de las preguntas del curso. |
| [28:04](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=1684s) | **Historia del TPU v2 y la decisión contra Ethernet** | Vahdat cuenta cómo el equipo debatió usar Ethernet o una memoria compartida distribuida para el supercomputador, y reconoce que se equivocó y aprendió de eso. |
| [30:07](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=1807s) | **Code red de ChatGPT y reorganización en Google** | Se habla de la reorganización que unió Brain y DeepMind y de cómo cambió la cultura de la empresa después de la aparición de ChatGPT. |
| [31:40](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=1900s) | **Optical circuit switches y topología torus** | Se explica que las redes ópticas con espejos reprogramables permiten reemplazar racks que fallan y crear topologías torus, con un uso complementario de switches eléctricos. |
| [37:50](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=2270s) | **Depreciación de hardware y planificación bajo incertidumbre** | Google deprecia su hardware en 6 años y replanifica cada día la capacidad, porque los pedidos de chips deben hacerse con mucha anticipación. |
| [40:24](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=2424s) | **Robótica: latencia, seguridad y escalado** | Vahdat sostiene que en robótica la latencia y la seguridad pesan más que el cómputo masivo remoto, y usa Waymo como ejemplo de robótica avanzada. |
| [41:57](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=2517s) | **Demanda de inferencia y trayectoria personal de Amin** | Se comenta el explosivo crecimiento de los coding agents y los acuerdos de cómputo, y Vahdat cuenta cómo pasó de profesor a Google. |
| [46:03](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=2763s) | **TPUs vs GPUs y especialización de hardware** | Se presentan las TPUs 8i para inferencia y 8T para entrenamiento, y se argumenta que la especialización es necesaria porque las CPUs ya no mejoran tan rápido. |
| [49:41](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=2981s) | **Supply chain, TSMC y mentalidad de suma cero** | Vahdat explica que los proveedores necesitan diversificar clientes y que el enfoque de ganadores y perdedores limita el análisis del ecosistema. |
| [53:16](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=3196s) | **Responsabilidad social y riesgos de la transición** | Se plantea que los tecnólogos deben construir salvaguardas y pensar cómo la IA transforma el trabajo, el aprendizaje y la vida cotidiana. |
| [54:51](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=3291s) | **Cuellos de botella reales y energía como límite** | Vahdat sostiene que el cuello de botella cambia día a día, pero que la energía abundante y asequible es el mayor desafío de innovación. |
| [57:27](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=3447s) | **Solar, eólica, baterías y datacenters en el espacio** | Se comparan las energías probadas con propuestas de datacenters orbitales, que son prometedoras pero tienen riesgos y horizontes de 5 a 10 años. |
| [59:00](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=3540s) | **Bitter lesson y el cómputo como cuello de botella** | Vahdat cita a Rich Sutton y argumenta que, incluso con mejoras algorítmicas como los transformers, el cómputo seguirá limitando el escalado en los próximos años. |
| [1:00:03](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=3603s) | **Equidad, agua, PUE y demand response con la comunidad** | Se explica que los datacenters deben aportar a la comunidad local, con decisiones sobre agua y energía y un programa de demand response con la red eléctrica. |
| [1:03:09](https://www.youtube.com/watch?v=VeTqsCpcDgg&t=3789s) | **Cierre y agradecimientos** | Vahdat resume que el objetivo es una escala óptima y eficiente que sea un activo para la comunidad, y el moderador agradece la charla. |

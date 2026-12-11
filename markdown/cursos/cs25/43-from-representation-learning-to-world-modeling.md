# From Representation Learning to World Modeling

**CS25 — Transformers United** · Clase 43 de 50 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=GBd7iuJkW08)

## Resumen

Charla de CS25 con Hazel Nam y Lucas Maes sobre world models basados en JEPA, la arquitectura predictiva que aprende en espacio latente en lugar de píxeles. Hazel presenta Causal-JEPA, que usa representaciones centradas en objetos y masking para aprender interacciones entre objetos, y Lucas presenta LeWorldModel, una versión simple de JEPA entrenada de punta a punta con SIGReg para evitar el colapso. Cierra con una ronda de preguntas sobre robótica, agentes y comparaciones con LLMs y modelos de difusión.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** JEPA (Joint-Embedding Predictive Architecture), World models, Colapso de representaciones, Causal-JEPA, Object-centric learning, Slot attention, Masking de objetos, LeWorldModel, SIGReg, Planning con MPC, Probing de física intuitiva, VICReg

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=GBd7iuJkW08) | **Introducción y presentación de los speakers** | Se presentan Hazel Nam y Lucas Maes, y se anuncia el orden de la charla y los temas que van a cubrir. |
| [01:08](https://www.youtube.com/watch?v=GBd7iuJkW08&t=68s) | **Qué es un world model y sus tres componentes** | Se define el world model como una función que predice el próximo estado a partir del estado previo y una acción, y se listan las tres piezas de diseño: buena representación, modelo de transición y modelo de dinámica. |
| [04:47](https://www.youtube.com/watch?v=GBd7iuJkW08&t=287s) | **JEPA frente a modelos generativos y la mirada energy-based** | Se contrasta predecir en espacio latente con predecir en espacio de píxeles y se interpreta JEPA como un modelo basado en energía que puede colapsar. |
| [07:27](https://www.youtube.com/watch?v=GBd7iuJkW08&t=447s) | **Prevención de colapso en V-JEPA y DINO World Model** | Se explican los mecanismos anticolapso como EMA, stop gradient y masking espaciotemporal en V-JEPA, y el uso de un encoder DINOv2 congelado en DINO World Model. |
| [09:37](https://www.youtube.com/watch?v=GBd7iuJkW08&t=577s) | **Causal-JEPA: objetivo y datasets de dinámica de objetos** | Se presenta el objetivo de entender la interacción entre objetos y se muestran los datasets Push-T, CLEVRER y PHYRE. |
| [12:16](https://www.youtube.com/watch?v=GBd7iuJkW08&t=736s) | **Object-centric learning y slot attention** | Se explica cómo slot attention asigna features de la imagen a slots, usando atención donde las keys y values son los features de entrada. |
| [14:20](https://www.youtube.com/watch?v=GBd7iuJkW08&t=860s) | **Masking de objetos como motor de aprendizaje causal** | Se usa la analogía del mono y el banano para explicar por qué enmascarar un objeto obliga al modelo a inferir su estado a partir de los demás. |
| [17:31](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1051s) | **Identidad de slots al enmascarar varios objetos** | Se discute el problema de que los slots no tienen orden fijo y se propone usar el primer time step no enmascarado como identidad del objeto. |
| [19:37](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1177s) | **Acción como nodo del grafo y arquitectura de C-JEPA** | Se propone tratar la acción como un nodo separado en lugar de concatenarla a los patches, y se resume la arquitectura con encoder centrado en objetos, masking y predictor bidireccional. |
| [22:16](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1336s) | **Resultados experimentales de C-JEPA** | Se muestran mejoras en preguntas contrafácticas de CLEVRER, planning en Push-T y el efecto de quitar el masking y cambiar el condicionamiento de acciones. |
| [28:36](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1716s) | **Dependencias causales y attention probing en PHYRE** | Se analizan los errores de física en PHYRE con attention probing y se define causalidad como dependencias predictivas dirigidas en el tiempo. |
| [32:48](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1968s) | **Supuestos y limitaciones de Causal-JEPA** | Se enumeran los supuestos teóricos (sin relaciones instantáneas, mecanismo compartido, objetos alineados, suficiencia de historia) y las limitaciones como oclusiones y la elección del número de máscaras. |
| [33:55](https://www.youtube.com/watch?v=GBd7iuJkW08&t=2035s) | **LeWorldModel: el problema del colapso en JEPA** | Se explica por qué el colapso aparece al aprender embeddings sin restricciones y se comparan las soluciones de V-JEPA, DINO World Model y PLDM con VICReg. |
| [38:39](https://www.youtube.com/watch?v=GBd7iuJkW08&t=2319s) | **LeWorldModel: receta simple con SIGReg** | Se presenta LeWorldModel como JEPA sin EMA, masking ni pretrained encoder, con un solo hiperparámetro y 16M de parámetros, y se explica SIGReg mediante proyecciones aleatorias hacia una gaussiana isotrópica. |
| [43:51](https://www.youtube.com/watch?v=GBd7iuJkW08&t=2631s) | **Planning y control online con LeWorldModel** | Se describe el planning por optimización de secuencias de acciones en el espacio latente y se comparan resultados en TwoRoom, Reacher, Push-T y OGBench Cube, junto con los tiempos de planning. |
| [51:18](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3078s) | **Física intuitiva, violaciones y decoder** | Se evalúa el encoder congelado con probes lineales y no lineales, se muestra la detección de perturbaciones como teletransportar el cubo y se visualizan predicciones con un decoder. |
| [57:05](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3425s) | **Limitaciones, líneas de investigación y stable-worldmodel** | Se mencionan el horizonte de planning corto, la falta de jerarquías, los entornos de juguete y la especificación de metas, y se presenta la librería open source stable-worldmodel. |
| [59:43](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3583s) | **Preguntas sobre world models en robótica frente a VLA** | Se discute si los world models son necesarios para physical AI frente a los modelos VLA y se responde sobre su uso como evaluadores de políticas. |
| [1:02:22](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3742s) | **Masking, planning y agentes basados en JEPA** | Se responde si el masking es necesario para aprender el world model y cómo se hace planning a largo horizonte, y se compara un agente JEPA con agentes basados en LLM. |
| [1:05:33](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3933s) | **Alucinaciones en JEPA frente a LLMs** | Se discute si JEPA alucina menos que los modelos basados en transformers y se distinguen las fuentes de alucinación en world models y en LLMs. |
| [1:08:12](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4092s) | **Diffusion, MPC y destilación de policies** | Se compara world models con modelos de difusión para control y se propone destilar planning con MPC en policies rápidas, en una analogía con sistemas 1 y 2. |

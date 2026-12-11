# Stanford Robotics Seminar ENGR319 | Winter 2026 | 𝚿0: An Open Foundation Model

**Videos sueltos de IA** · Clase 12 de 98 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=popjDuA-whA)

## Resumen

Rui Wang presenta π0-style trabajo de su lab sobre un modelo fundacional abierto para manipulación local con robots humanoides, que combina locomoción y manipulación con un modelo Vision-Language-Action. Explica el uso de datos egocéntricos de humanos a gran escala para el preentrenamiento, la tokenización de acciones, un head MMDiT, y un sistema de real-time chunking para desplegar el modelo en un Unitree G1. Cierra con resultados comparativos, demos reales, otros trabajos de teleoperación y líneas futuras.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Vision-Language-Action (VLA), Manipulación local humanoide, Datos egocéntricos humanos, Pirámide de datos para robot learning, Sim-to-real gap, Tokenización de acciones (FAST, DCT), Flow matching, MMDiT / joint attention, Real-time action chunking, Teleoperación con VR y guantes, Retargeting de manos, Action expert

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=popjDuA-whA) | **Motivación: avances recientes en robótica** | Se muestran ejemplos de autos autónomos, robots humanoides y manipuladores que motivan el auge de la robótica basada en aprendizaje. |
| [01:36](https://www.youtube.com/watch?v=popjDuA-whA&t=96s) | **Factores que impulsan el progreso robótico** | Se repasan hardware (Unitree, Shadow Hand, sensado táctil), algoritmos (VLA, world models) y datos (simulación y captura real). |
| [05:15](https://www.youtube.com/watch?v=popjDuA-whA&t=315s) | **Brecha hacia humanoides útiles y objetivo del lab** | Se explica por qué todavía faltan humanoides que trabajen en fábricas o casas, y se plantea la meta de un modelo unificado que controle locomoción y manipulación. |
| [06:49](https://www.youtube.com/watch?v=popjDuA-whA&t=409s) | **Pirámide de datos: internet, simulación y teleoperación** | Se comparan las fuentes de datos según su ruido, la brecha física con la simulación y el costo de la teleoperación real. |
| [09:58](https://www.youtube.com/watch?v=popjDuA-whA&t=598s) | **Desafíos del espacio de acción y del despliegue** | Se contrasta un brazo fijo de 18 DOF con un humanoide de unos 43 DOF y se mencionan la latencia de inferencia y el jitter en tiempo real. |
| [13:06](https://www.youtube.com/watch?v=popjDuA-whA&t=786s) | **Datos egocéntricos humanos y preguntas de captura** | Se justifican los datos egocéntricos por escalabilidad y alineación de observaciones y acciones, y se responde sobre campos de visión, cámaras y guantes de tres dedos. |
| [18:15](https://www.youtube.com/watch?v=popjDuA-whA&t=1095s) | **Setup de teleoperación con VR y guantes** | Se describe el uso de un headset VR, trackers IMU y guantes Manus para controlar el cuerpo completo, combinando IK multiobjetivo en la parte superior y una política RL en la inferior. |
| [20:20](https://www.youtube.com/watch?v=popjDuA-whA&t=1220s) | **Dataset HumanoidEveryday y benchmark de políticas** | Se presenta un dataset con más de 10.000 trayectorias y 260 tareas, se reduce la latencia de control y se comparan DP, DP3, Pi0.5 y GR00T 1.5. |
| [25:36](https://www.youtube.com/watch?v=popjDuA-whA&t=1536s) | **Pipeline de dos etapas con video egocéntrico** | Se explica el preentrenamiento de un VLM con video egocéntrico y acciones discretas, seguido de un post-entrenamiento de un action expert con datos de teleoperación. |
| [27:16](https://www.youtube.com/watch?v=popjDuA-whA&t=1636s) | **Tokenización de acciones con FAST** | Se describe cómo FAST comprime acciones continuas de 48 dimensiones en tokens discretos mediante DCT, cuantización y BPE, y el fine-tuning del tokenizer. |
| [31:24](https://www.youtube.com/watch?v=popjDuA-whA&t=1884s) | **Post-entrenamiento con flow matching y MMDiT** | Se congela el backbone VLM, se entrena el action expert con flow matching sobre datos de teleoperación y se propone el MMDiT head con atención conjunta en lugar de cross-attention. |
| [35:40](https://www.youtube.com/watch?v=popjDuA-whA&t=2140s) | **Real-time chunking y arquitectura cliente-servidor** | Se explica cómo evitar pausas y saltos entre chunks de acciones mediante inpainting en entrenamiento, y cómo se separan el robot cliente y el servidor GPU a 30 Hz. |
| [43:40](https://www.youtube.com/watch?v=popjDuA-whA&t=2620s) | **Resultados frente a GR00T y pi0.5 con ablations** | Se reporta una mejora de 40% sobre GR00T 1.6 usando alrededor de 10% de los datos de preentrenamiento, junto con ablations sobre una tarea de largo horizonte. |
| [45:13](https://www.youtube.com/watch?v=popjDuA-whA&t=2713s) | **Demos en tiempo real y preguntas sobre comparativas** | Se muestran ocho tareas domésticas de cuerpo completo controladas por el VLA sin teleoperación, y se discute por qué pi0.5 rinde mejor en tareas de mesa. |
| [50:11](https://www.youtube.com/watch?v=popjDuA-whA&t=3011s) | **Teleoperación whole-body con IMU y manos Wuji** | Se presenta un sistema basado en trackers IMU y retargeting aprendido con un MLP, entrenado con datos recolectados mediante IK por optimización. |
| [58:02](https://www.youtube.com/watch?v=popjDuA-whA&t=3482s) | **Direcciones futuras: escalar datos y modelos** | Se plantea escalar de 1.000 a 1 millón de horas de datos, mejorar los dispositivos de captura y desarrollar modelos más eficientes en datos. |
| [59:34](https://www.youtube.com/watch?v=popjDuA-whA&t=3574s) | **Preguntas finales: contexto, estéreo y fuerza** | Se discute si los modelos aprenden comportamiento o entorno, si el estéreo es crítico, la generalización zero-shot y la necesidad de control por fuerza y torque. |

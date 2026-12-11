# From World Models to World Agents

**EE292R — AI and Data for Science** · Clase 3 de 3 · 54 min · [Ver en YouTube](https://www.youtube.com/watch?v=IfkeGU4bEJI)

## Resumen

Charla sobre world models de video: generadores autoregresivos de video, condicionados por acciones, que funcionan como motores de simulación aprendidos de datos, a diferencia de los simuladores tradicionales. Se explican los fundamentos de los diffusion models, los problemas de contexto largo, multijugador, control y drift, y su uso en robótica con video action models, cerrando con desafíos abiertos y preguntas.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md)

**Conceptos:** world model, Genie 3, diffusion / flow matching, latent space (VAE), diffusion transformer, KV cache, exposure bias / drift, FramePack, BAgger, inverse dynamics, world action model, sim-to-real gap

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IfkeGU4bEJI) | **Qué es un world model y quiénes lo usan** | Se presenta Genie 3 como video generator condicionado por acciones y se repasan los usos en automotriz (data augmentation de eventos raros) y el auge de startups y empresas del área. |
| [03:18](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=198s) | **Simuladores tradicionales vs. world models** | Se comparan ventajas y desventajas (estado explícito, interpretabilidad, sim-to-real gap vs. fotorrealismo y dinámicas aprendidas) y las aplicaciones: entrenamiento, evaluación, juegos y generación de datos. |
| [06:51](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=411s) | **Fundamentos de diffusion y flow matching** | Se explica cómo se aprende el flujo de ruido gaussiano a datos, el proceso forward, la predicción de velocity con loss L2 y el trabajo en latent space con VAE. |
| [12:30](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=750s) | **Condicionamiento y world models de video** | Diffusion transformer condicionado por texto, frames de contexto vía KV cache, acciones y señales de control; definición de world action model y de video world model. |
| [17:24](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=1044s) | **Open loop, closed loop y problemas abiertos** | Se distinguen los escenarios open loop, closed loop e híbrido anclado, y se listan los desafíos: contexto largo, control y drift. |
| [18:59](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=1139s) | **El problema del contexto largo** | Con el ejemplo de Oasis se muestra la falta de consistencia por contexto corto y el costo cuadrático de self-attention con miles de tokens de video. |
| [23:14](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=1394s) | **Memoria humana y FramePack** | Inspirándose en los sistemas de memoria humanos, se presenta FramePack, que submuestrea el pasado en espacio y tiempo para extender el contexto. |
| [25:49](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=1549s) | **Memoria espacial con nube de puntos** | Se construye un mapa 3D global a partir de depth maps fusionados y se renderiza como condicionamiento para mantener consistencia al revisitar lugares. |
| [27:24](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=1644s) | **Motor de juego multijugador con diffusion** | Usando Doom y un mapa compartido como condicionamiento, se logra un juego multijugador sin drift, alojado públicamente con miles de jugadores. |
| [30:35](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=1835s) | **Controlabilidad: cámara, manos y tiempo** | Se muestran control de camera pose, hand control para VR y Bullet Time con control independiente del tiempo global y la cámara. |
| [33:24](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=2004s) | **Drift, exposure bias y BAgger** | Se explica el error acumulado en el rollout autoregresivo y la solución BAgger, que post-entrena con versiones degradadas del propio modelo reproducidas en reversa. |
| [36:27](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=2187s) | **Agradecimiento a Marlowe y recursos de GPU** | Se destaca la importancia del cluster compartido Marlowe para la investigación académica. |
| [36:59](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=2219s) | **Video action models para robótica** | Se plantea entrenar la política como generación de video más inverse dynamics para aprovechar videos web sin etiquetas de acción, con demos industriales y de logística. |
| [44:17](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=2657s) | **Desafíos abiertos del área** | Contexto largo, planning y razonamiento con VLM, eficiencia y distillation, representation learning, agentic world models y world action models. |
| [47:27](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=2847s) | **Preguntas: tiempo, verificación y modelos base** | Se discute cómo se representa el tiempo, cómo detectar errores con verificadores, la dificultad del pre-training y la madurez de los modelos base. |
| [51:36](https://www.youtube.com/watch?v=IfkeGU4bEJI&t=3096s) | **Preguntas: nube de puntos y hallucination** | Se responde cómo se condiciona el mapa, su crecimiento, y por qué mantenerse anclado a observaciones físicas mitiga la hallucination en robótica. |

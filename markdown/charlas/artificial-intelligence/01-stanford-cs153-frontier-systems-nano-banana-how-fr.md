# Stanford CS153 Frontier Systems | Nano Banana: How Frontier Models Get Built with Robert Riachi

**Artificial Intelligence** · Clase 1 de 58 · 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=TyXdoxxVgYU)

## Resumen

Rob Riachi, investigador de DeepMind, cuenta cómo pasó de software engineer sin formación en ML a trabajar en modelos de imagen como Nano Banana. Repasa el proceso de un frontier model, desde elegir un eval y preparar datos hasta el post-training, el deployment y el feedback de usuarios, y da consejos para un proyecto final de una sola persona.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Native image generation, Pre-training vs post-training, Supervised fine-tuning, Evals y hill climbing, Atribución de fallas a datos, Feedback loop con usuarios, CUDA y optimización de GPU, Distillation, Isoflop y escalado tipo Chinchilla, Reinforcement learning en post-training, Inferencia en tiempo real para multimodal, Modelos any-to-any

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=TyXdoxxVgYU) | **Presentación del invitado y contexto del curso** | Se presenta a Rob Riachi, su trabajo en DeepMind y el objetivo de la clase sobre cómo se construyen los modelos de frontera. |
| [01:44](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=104s) | **Trayectoria de software engineer a investigador de ML** | Rob cuenta cómo aprendió CUDA por su cuenta, construyó un ray tracer y un modelo de super resolución, y luego contribuyó a proyectos open source como nanoGPT y Whisper. |
| [05:23](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=323s) | **Trabajo en DeepMind y el salto de text-to-image a edición** | Explica su rol aplicado en la familia Imagen, el trabajo con distillation y post-training, y la idea de usar LLMs para generalizar en edición de imágenes. |
| [09:31](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=571s) | **Lanzamiento de Gemini native image y comparación con OpenAI** | Cuenta el primer modelo de imagen nativo en Gemini, los trade-offs de calidad frente a capacidades, y cómo Nano Banana y Nano Banana Pro mejoraron la calidad absoluta. |
| [11:34](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=694s) | **Pre-training en Gemini y cómo se entrena un frontier model** | Relata su trabajo en pre-training multimodal y en Gemini 2.5 y 3, y cómo esos cambios fueron saltos grandes para el equipo. |
| [12:36](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=756s) | **Proyecto final como laboratorio de una persona** | Se plantea cómo arrancar un proyecto final: partir de una capacidad valiosa, elegir un eval de nicho y tomar el enfoque de hacer lo que hoy no existe, en vez de seguir un user journey clásico. |
| [17:15](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=1035s) | **Datos para pre-training y post-training** | Distingue datos de alto volumen para pre-training de datos de alta calidad para post-training, y recomienda revisar a mano lo que entra al modelo en cada etapa. |
| [20:23](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=1223s) | **Probar el modelo y atribuir fallas a datos** | Explica que el estado del arte hoy se mide por la percepción de usuarios, y propone diagnosticar fallas revisando evals, checkpoints intermedios y la cobertura de los datos. |
| [23:57](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=1437s) | **Comunidad del curso y Discord como sandbox para testear** | El curso invita a usar el Discord de alumni y la comunidad de Stanford para probar modelos y conseguir usuarios tempranos. |
| [25:29](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=1529s) | **Deployment y feedback loop con usuarios reales** | Describe el deployment como un loop tipo RL donde los usuarios son el entorno, y propone armar un eval de fallas reales para medir qué le importa a la gente. |
| [28:37](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=1717s) | **Competir con labs grandes apostando al usuario** | Argumenta que una persona puede ganar en el vínculo cercano con usuarios y power users, y que la mejor preparación es volverse AI native y aprender construyendo. |
| [32:15](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=1935s) | **Pixel space vs representaciones abstractas** | Se discute si conviene modelar el mundo en píxeles o en representaciones de alto nivel, y cómo depende del cómputo disponible y de la tarea. |
| [35:20](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=2120s) | **Expertos de otras disciplinas y consecuencias de segundo orden** | Se habla del rol de filósofos y especialistas de otros campos, y de cómo el equipo consulta a expertos en seguridad e impacto económico durante el entrenamiento. |
| [40:32](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=2432s) | **Reinforcement learning en el pipeline de frontier** | Explica por qué RL es hoy uno de los componentes más importantes del post-training, junto con sus riesgos como el reward hacking y la calidad de los entornos. |
| [42:05](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=2525s) | **Generación multimodal en tiempo real** | Describe por qué generar video o mundos en tiempo real es mucho más difícil que servir texto, por el volumen de tokens y la latencia que el usuario percibe. |
| [45:11](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=2711s) | **Modelos any-to-any aplicados a ciencia y visión a futuro** | Conecta la arquitectura omni con aplicaciones en biología, química y AlphaFold, y responde qué haría con tiempo libre pensando en energía y abundancia. |
| [47:13](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=2833s) | **Arquitecturas que escalan: isoflop y Chinchilla** | Explica que conviene elegir arquitecturas que escalen bien según el presupuesto de cómputo y la restricción (flops o serving), más que las que solo funcionan en escala chica. |
| [50:51](https://www.youtube.com/watch?v=TyXdoxxVgYU&t=3051s) | **El rol del investigador en la era de super inteligencia** | Rob opina que el investigador va a dirigir y guiar modelos muy capaces, y que lo importante es tener pasión y saber qué problema vale la pena resolver. |

# From Language Models to Native Multimodal Intelligence

**CS25 — Transformers United** · Clase 50 de 50 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=NDdc39KYqDU)

## Resumen

Victoria Lin (Thinking Machines Lab) explica cómo convertir imágenes, audio y video en tokens para que un transformer los procese igual que texto, y repasa arquitecturas como Chameleon, Transfusion y Mixture of Transformers. También discute qué tan bien se transfiere el aprendizaje entre comprensión y generación, y los límites de next token prediction para el mundo físico.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** Modelos multimodales nativos, Tokenización de todas las modalidades, Patchify, VQ-VAE y codebook, Chameleon (tokens discretos), Transfusion (autoregresión + difusión), Mixture of Transformers (MoT), Mixture of Experts, Atención bidireccional sobre imágenes, Scaling laws multimodales, Next token prediction, Modelos Omni

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NDdc39KYqDU) | **Presentación de la ponente y repaso de LLMs** | Se presenta a Victoria Lin y se recuerda cómo funcionan los LLMs con next token prediction y su escalado, y por qué el lenguaje solo no alcanza. |
| [02:52](https://www.youtube.com/watch?v=NDdc39KYqDU&t=172s) | **Tokenizar todas las modalidades en una secuencia** | Se define el paradigma nativo multimodal: texto, imagen, audio y video se convierten en tokens (con patchify) para entrenarlos con el mismo objetivo autoregresivo. |
| [07:41](https://www.youtube.com/watch?v=NDdc39KYqDU&t=461s) | **Modelos de entrada multimodal y modelos Omni** | Se distingue entre modelos que solo generan texto y los Omni que generan imágenes y audio, y se comenta que el escalado también aplica a lo multimodal. |
| [11:25](https://www.youtube.com/watch?v=NDdc39KYqDU&t=685s) | **Chameleon: discretizar imágenes con VQ-VAE** | Se explica cómo Chameleon discretiza imágenes con un codebook y entrena texto e imágenes intercalados desde cero, con sus limitaciones de pérdida de información. |
| [16:46](https://www.youtube.com/watch?v=NDdc39KYqDU&t=1006s) | **Transfusion: autoregresión y difusión en un transformer** | Se presenta Transfusion, que usa representaciones continuas, predice texto de forma autoregresiva y genera imágenes por difusión, con atención bidireccional sobre las imágenes. |
| [20:36](https://www.youtube.com/watch?v=NDdc39KYqDU&t=1236s) | **Mixture of Transformers: parámetros por modalidad** | Se describe MoT, con proyecciones y feedforward separados por modalidad pero atención conjunta, y sus resultados de escalado frente a dense y MoE. |
| [28:42](https://www.youtube.com/watch?v=NDdc39KYqDU&t=1722s) | **Extender modelos congelando el texto y preguntas** | Se muestra cómo sumar generación de imagen o voz a un modelo de texto congelado, y se responde si comprensión y generación de imágenes se benefician mutuamente. |
| [31:49](https://www.youtube.com/watch?v=NDdc39KYqDU&t=1909s) | **Trabajos derivados: BAGEL, pensar antes de generar y robótica** | Se mencionan BAGEL (razonar antes de generar imágenes) y el uso de arquitecturas tipo MoT para predecir acciones en robótica. |
| [35:30](https://www.youtube.com/watch?v=NDdc39KYqDU&t=2130s) | **Transferencia entre comprensión y generación** | Se analiza que mejorar la comprensión ayuda a generar, pero entrenar generación de video o imagen casi no mejora la comprensión, con hipótesis sobre por qué el lenguaje es distinto. |
| [39:11](https://www.youtube.com/watch?v=NDdc39KYqDU&t=2351s) | **Límites de los modelos Omni en el mundo físico** | Se resume que estos modelos dominan el procesamiento digital, pero aún falta resolver razonamiento espacial, tiempo real y control robótico, con costos computacionales altos. |
| [41:49](https://www.youtube.com/watch?v=NDdc39KYqDU&t=2509s) | **Preguntas sobre representaciones, JEPA y video** | Se discute cómo intercambiar información entre modalidades con parámetros separados, el rol de JEPA y si entrenar con video mejora el conocimiento general. |
| [48:14](https://www.youtube.com/watch?v=NDdc39KYqDU&t=2894s) | **Renderizar texto como imagen para unificar modalidades** | Se debate si conviene representar el texto como imágenes (OCR) para unificar modalidades, concluyendo que probablemente sea menos eficiente que el texto simbólico. |
| [53:29](https://www.youtube.com/watch?v=NDdc39KYqDU&t=3209s) | **Representaciones orientadas a objetos y unificación** | Se plantea si una sola representación visual puede servir para percepción, generación y razonamiento, y se citan trabajos que unifican encoders de comprensión y generación. |
| [55:41](https://www.youtube.com/watch?v=NDdc39KYqDU&t=3341s) | **¿Es suficiente next token prediction?** | Se debate si la predicción del siguiente token es el mejor objetivo, con la idea de que la red podría aprender estructuras latentes más allá de esa superficie. |
| [58:20](https://www.youtube.com/watch?v=NDdc39KYqDU&t=3500s) | **Razonamiento espacial y modelos visión-lenguaje-acción** | Se comenta el estado del arte en razonamiento espacial y robótica, donde los modelos visión-lenguaje-acción usan VLMs como backbone. |
| [59:51](https://www.youtube.com/watch?v=NDdc39KYqDU&t=3591s) | **Razonamiento en texto frente a video y datos sintéticos** | Se discute si el razonamiento visual necesita pasar por el lenguaje, la escasez de datos de video con razonamiento y el rol de los datos sintéticos. |

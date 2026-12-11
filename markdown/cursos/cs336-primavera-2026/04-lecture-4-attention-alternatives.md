# Lecture 4: Attention Alternatives

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 4 de 18 · 1 h 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=cKSwj_qZ8Jg)

## Resumen

La clase presenta alternativas al attention cuadrático para manejar contextos largos (linear attention, Mamba-2, gated delta net, sparse attention tipo DSA) y luego explica en profundidad mixture of experts: routing, diseño de experts, estabilidad y balanceo de carga durante el entrenamiento, aspectos de sistemas y la evolución de DeepSeekMoE.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** linear attention, asociatividad de la multiplicación, Mamba-2, gated delta net, hybrid architectures, DSA (sparse attention), mixture of experts, top-k routing, shared experts, load balancing loss, expert parallelism, upcycling, multihead latent attention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=cKSwj_qZ8Jg) | **Introducción y motivación del contexto largo** | Se plantea que el costo de attention crece cuadráticamente con el contexto, y se mencionan hybrids de attention local/global y Flash Attention como mejoras de constantes. |
| [05:15](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=315s) | **Linear attention y asociatividad** | Quitando el softmax y reordenando los paréntesis, attention pasa a costo lineal y puede verse como un RNN con estado fijo, útil para inferencia. |
| [11:34](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=694s) | **Mamba-2 y gating en state space models** | Se agrega un gate dependiente solo de la entrada al estado recurrente, manteniendo la dualidad entre forma paralela (training) y serial (inferencia). |
| [14:06](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=846s) | **Gated delta net y arquitecturas híbridas** | Gated delta net suma un segundo gate y una proyección que borra la key actual; se muestran modelos híbridos como Qwen 3.5 y estudios sobre la proporción de capas lineales. |
| [20:55](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=1255s) | **Preguntas sobre linear attention y recurrencias** | Se aclara dónde está la pérdida (al quitar el softmax) y para qué sirve el término residual en Mamba-2. |
| [22:41](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=1361s) | **Sparse attention con indexer (DSA)** | DeepSeek usa un lightning indexer que selecciona top-k tokens y hace attention completa solo sobre ese subconjunto, agregado en la etapa de extensión a contexto largo. |
| [27:26](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=1646s) | **Preguntas: costo del indexer, FP4 y trade-offs de SSMs** | Se discuten el costo cuadrático liviano del indexer, la precisión baja en attention y la limitación de expresividad por el estado finito. |
| [34:10](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=2050s) | **Qué es mixture of experts y por qué importa** | Un MoE reemplaza el MLP por varios experts activando solo algunos, sumando parámetros sin sumar flops, con mejores resultados a igual compute y una nueva dimensión de paralelismo. |
| [40:28](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=2428s) | **MoEs en la práctica y dificultades** | Se repasa el panorama de modelos MoE abiertos (Qwen, DeepSeek, etc.), el routing a nivel token y por qué cuestan tanto en infraestructura y entrenamiento. |
| [47:18](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=2838s) | **Diseño de routers y top-k** | Se comparan token choice, expert choice, hashing, RL y linear assignment; el estándar es top-k token choice con producto interno. |
| [54:04](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=3244s) | **Shared experts y fine-grained experts** | DeepSeekMoE introduce experts más chicos y algunos compartidos siempre activos, con ablaciones que muestran mejoras. |
| [58:18](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=3498s) | **Entrenar MoEs y load balancing** | Se descartan RL y perturbaciones estocásticas frente a heurísticas: una auxiliary loss de balanceo evita el colapso de experts, con ablaciones de OlMoE. |
| [1:11:30](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=4290s) | **Sistemas: expert parallelism y comunicación** | Se explica el paralelismo de experts, el uso de sparse matmul, la proyección a menor dimensión para reducir comunicación y el problema de tokens descartados. |
| [1:16:48](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=4608s) | **Estabilidad, fine-tuning y upcycling** | Softmax del router con float32 y z-loss, overfitting al hacer fine-tuning de MoEs, y upcycling de modelos densos a MoE. |
| [1:21:55](https://www.youtube.com/watch?v=cKSwj_qZ8Jg&t=4915s) | **Evolución de DeepSeekMoE v1, v2 y v3** | Se recorre cómo evolucionó el diseño, con balanceo por dispositivo, balanceo sin aux-loss, multihead latent attention, multitoken prediction y cierre de la clase. |

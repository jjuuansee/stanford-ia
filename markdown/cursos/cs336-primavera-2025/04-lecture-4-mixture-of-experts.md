# Lecture 4: Mixture of experts

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 4 de 17 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=LPv1KfUXLCo)

## Resumen

Clase de CS336 sobre Mixture of Experts (MoE): cómo se reemplaza el FFN denso por varios expertos activados de forma esparsa mediante un router, por qué da mejor performance a igual FLOPs, y cómo se resuelven el routing, el entrenamiento no diferenciable y la estabilidad. Cierra recorriendo la evolución de la arquitectura DeepSeek (V1, V2, V3), incluyendo MLA y MTP.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Mixture of Experts, router top-K, token choice vs expert choice, fine-grained experts, shared experts, load balancing loss, auxiliary loss-free balancing, expert parallelism, z-loss, upcycling, Multi-head Latent Attention (MLA), Multi-token prediction (MTP)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LPv1KfUXLCo) | **Intro y motivación de los MoE** | Se presenta el MoE como la arquitectura detrás de los modelos de punta actuales (DeepSeek, Grok, Llama 4) y la idea de reemplazar el FFN por un router más varios expertos esparsos. |
| [03:42](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=222s) | **Evidencia: MoE supera a modelos densos** | Resultados de Switch Transformer, OlMoE y DeepSeek-V2 muestran mejor loss y performance a igual cantidad de FLOPs o de parámetros activados. |
| [07:52](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=472s) | **Expert parallelism y MoE en el ecosistema abierto** | Los expertos permiten un nuevo eje de paralelismo, y se repasa quiénes adoptaron MoE (Qwen, DeepSeek, Mixtral, Llama 4) incluyendo el upcycling de Qwen1.5. |
| [12:28](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=748s) | **Por qué los MoE no son más populares** | Se explican la complejidad de infraestructura y el problema del routing no diferenciable, y qué variantes de diseño existen (MoE en MLP vs attention). |
| [15:36](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=936s) | **Tipos de routing: token choice vs expert choice** | Se comparan token choice, expert choice y asignación global, y se muestra que token choice top-K es lo que usa casi todo el mundo. |
| [21:18](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=1278s) | **Mecánica del router top-K** | Se recorre la ecuación del router: inner product con vectores de expert, softmax, top-K, gating y suma con la residual stream, junto con preguntas sobre normalización y sampling. |
| [32:16](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=1936s) | **Fine-grained y shared experts** | La innovación de DeepSeek de cortar los expertos en piezas más chicas y sumar expertos compartidos, con ablations de DeepSeek y OlMoE. |
| [37:04](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=2224s) | **Configuraciones comunes en MoEs recientes** | Comparación de la cantidad de expertos, activos y ratios de tamaño en Mixtral, DeepSeek, Qwen, OlMoE y Llama 4. |
| [41:50](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=2510s) | **Entrenar el routing: RL y exploración estocástica** | Se explica que el routing no es diferenciable y se repasan RL y perturbaciones con ruido como alternativas, ambas abandonadas en la práctica. |
| [47:40](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=2860s) | **Losses de balanceo y balanceo sin auxiliar loss** | El f·P loss del Switch Transformer, el balanceo por expert y por device, y el truco de DeepSeek-V3 con sesgos b_i aprendidos online. |
| [55:07](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=3307s) | **Por qué balancear: ablation y hashing** | Sin balanceo el modelo colapsa a uno o dos expertos; se discuten además por qué el hashing igual funciona y cómo se distribuyen expertos entre GPUs. |
| [59:22](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=3562s) | **Aspectos de sistemas: all-to-all, sparse matmul y token dropping** | Cómo funciona la comunicación en expert parallelism, el uso de librerías como MegaBlocks y la estocasticidad en inferencia por token dropping. |
| [1:05:09](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=3909s) | **Estabilidad, fine-tuning y upcycling** | Router en float32, z-loss, problemas de overfitting al hacer fine-tuning de MoEs y el upcycling de modelos densos (MiniCPM, Qwen). |
| [1:10:26](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=4226s) | **Evolución de DeepSeek MoE: V1, V2 y V3** | Cómo la arquitectura MoE casi no cambia entre versiones, con el agregado de top-M devices, balanceo de comunicación, sigmoid gating y balanceo sin auxiliar loss. |
| [1:16:44](https://www.youtube.com/watch?v=LPv1KfUXLCo&t=4604s) | **MLA y multi-token prediction en DeepSeek-V3** | Multi-head Latent Attention comprime el KV cache con una proyección de menor dimensión, y MTP predice un token extra a futuro; cierre con conclusiones sobre MoE. |

# Lecture 7: Parallelism 1

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 7 de 17 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=l1RJcDjzK8M)

## Resumen

Clase de Stanford CS336 sobre paralelismo multi-máquina para entrenar modelos grandes: jerarquía de hardware y operaciones colectivas, data parallelism (ZeRO/FSDP), model parallelism (pipeline y tensor), sequence parallelism para activaciones, y cómo combinarlos en 3D/4D parallelism con ejemplos reales (Megatron, DeepSeek, Llama 3, Gemma 2).

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** all-reduce, reduce-scatter y all-gather, data parallelism, ZeRO stages 1-3, FSDP, pipeline parallelism, pipeline bubble, tensor parallelism, sequence parallelism, activation recomputation, 3D parallelism, batch size como recurso

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=l1RJcDjzK8M) | **Motivación del multi-machine parallelism** | Por qué un solo GPU no alcanza en compute ni memoria, y la jerarquía de hardware (NVLink dentro del nodo, InfiniBand entre nodos). |
| [04:44](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=284s) | **Operaciones colectivas de comunicación** | All-reduce, broadcast, reduce, all-gather y reduce-scatter, y la equivalencia all-reduce = reduce-scatter + all-gather. |
| [08:23](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=503s) | **Topologías: GPU vs TPU** | Comparación entre la red all-to-all de GPUs (hasta 256) y la malla toroidal de TPUs, y los objetivos de escalado lineal de memoria y compute. |
| [12:33](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=753s) | **Tres ejes de paralelismo y data parallelism naive** | Panorama de data, model y activation parallelism, y el costo de SGD distribuido con all-reduce de gradientes. |
| [16:11](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=971s) | **Memoria del optimizer y ZeRO stage 1** | Se desglosan los 16 bytes por parámetro y se muestra cómo shardear el estado de Adam sin costo extra de comunicación. |
| [27:17](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=1637s) | **ZeRO stage 2: sharding de gradientes** | Reducir los gradientes capa por capa durante el backward para nunca instanciar el gradiente completo. |
| [30:00](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=1800s) | **ZeRO stage 3 / FSDP y overlap** | Sharding de parámetros con all-gather bajo demanda, costo de 3x y cómo se oculta la comunicación solapándola con el cómputo. |
| [38:15](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=2295s) | **Resumen de ZeRO y límite del batch size** | Modelos que entran con cada stage, y por qué el batch size es un recurso finito (critical batch size) que limita data parallel. |
| [45:07](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=2707s) | **Pipeline parallelism y el bubble** | Cortar el modelo por capas, el bubble de utilización, micro-batches y cuándo conviene usarlo en enlaces lentos. |
| [51:25](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=3085s) | **Zero bubble pipelining** | Separar el backward de activaciones (B) del de pesos (W) para rellenar los bubbles, con su enorme complejidad de implementación. |
| [55:36](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=3336s) | **Tensor parallelism** | Partir las matrices en submatrices con all-reduce en forward y backward, y por qué se limita a 8 GPUs dentro de un nodo. |
| [1:03:25](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=3805s) | **Memoria de activaciones y sequence parallelism** | Fórmula de activación por capa, y cómo shardear LayerNorm y dropout por secuencia junto con recomputation para reducirla. |
| [1:11:17](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=4277s) | **Context parallel y expert parallelism** | Ring attention para secuencias largas y expert parallelism para MoE como variante de tensor parallel. |
| [1:13:21](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=4401s) | **Tabla comparativa y trade-offs de recursos** | Comparación de DDP, FSDP, pipeline y tensor parallel según memoria, ancho de banda y batch size, con el diagrama del TPU book. |
| [1:17:01](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=4621s) | **Regla práctica de 3D/4D parallelism** | Receta: tensor parallel hasta el nodo, luego pipeline o ZeRO 3 para que entre el modelo, data parallel para el resto y gradient accumulation. |
| [1:19:04](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=4744s) | **Megatron: ablations de paralelismo** | Tabla de configuraciones de 1.7B a 1T parámetros, escalado lineal de flops y activation recomputation. |
| [1:21:13](https://www.youtube.com/watch?v=l1RJcDjzK8M&t=4873s) | **Casos reales y fallas de hardware** | Estrategias de OLMo, DeepSeek, Yi, Llama 3 y Gemma 2, más fallas de GPU y corrupción silenciosa de datos al escalar. |

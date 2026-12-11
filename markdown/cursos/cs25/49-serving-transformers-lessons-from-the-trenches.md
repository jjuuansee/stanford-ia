# Serving Transformers: Lessons from the Trenches

**CS25 — Transformers United** · Clase 49 de 50 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZUdIsRZhWXI)

## Resumen

Charles, de Modal, explica cómo servir modelos de lenguaje en producción, que es donde los modelos terminan generando valor, en vez de enfocarse solo en entrenarlos. Recorre los arquetipos de aplicaciones y sus workloads y SLOs, los motores de inferencia, el hardware y el despliegue con autoscaling, la observabilidad y las técnicas de optimización como speculative decoding y cuantización.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** inferencia vs. entrenamiento, prefill y decode, KV cache y prefix caching, TTFT y latencia inter-token, SLO y SLA, arithmetic intensity, motores de inferencia (vLLM, SGLang, TensorRT-LLM), CUDA graphs, speculative decoding, cuantización FP8/FP4, autoscaling de réplicas, observabilidad y logging de token IDs

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZUdIsRZhWXI) | **Por qué importa la inferencia frente al entrenamiento** | Se presenta al orador y se argumenta que la inferencia es donde se genera el ingreso, mientras que el entrenamiento es un centro de costos. |
| [08:21](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=501s) | **Arquetipos de aplicaciones LLM: chatbot, agente y procesador de datos** | Se clasifican las aplicaciones en chatbot plus, agentes de fondo y procesadores de datos según sus restricciones de latencia y volumen. |
| [11:31](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=691s) | **Definición de workloads, QPS, prefix reuse y latencia** | Se explica cómo describir un workload con QPS, tokens de entrada y salida, prefix reuse y presupuestos de TTFT y tiempo por token. |
| [18:56](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=1136s) | **Métricas por réplica y benchmark de throughput** | Se propone razonar por réplica y medir latencia mínima y throughput máximo para escalar luego la cantidad de réplicas. |
| [23:10](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=1390s) | **Modelos: efficiency-bound frente a capability-bound** | Se distingue entre workloads donde el costo manda y modelos abiertos chicos, y workloads donde la capacidad exige modelos grandes multi-GPU y multi-nodo. |
| [33:07](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=1987s) | **Motores de inferencia: scheduler, tokenización y comparativa** | Se describe la arquitectura de un motor (servidor, tokenizers, scheduler en CPU, detokenizers) y se comparan vLLM, SGLang y TensorRT-LLM. |
| [40:04](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=2404s) | **Hardware: prefill, decode, HBM y tensor cores** | Se explica por qué decode tiene baja intensidad aritmética y por qué importan la HBM, el form factor SXM y los tensor cores, con comentarios sobre CPUs, TPUs y otros chips. |
| [48:59](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=2939s) | **Despliegue en cloud, fallas de GPUs y variabilidad de tráfico** | Se explican la latencia de red, la alta tasa de fallas de las GPUs y la baja utilización causada por la variabilidad del tráfico. |
| [53:10](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=3190s) | **Autoscaling, buffers de réplicas y arranque rápido** | Se describen buffers de máquinas ociosas, carga perezosa de archivos y checkpoint/restore para acelerar el arranque de réplicas. |
| [56:52](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=3412s) | **Bugs de modelo, tokenizers y observabilidad** | Se clasifican los bugs en de aplicación, de calidad del modelo y de performance, y se insiste en loguear token IDs y no solo strings. |
| [1:01:41](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=3701s) | **Evals y métricas para observabilidad de inferencia** | Se recomienda tratar las evals como tests permanentes y loguear métricas de TTFT, TPOT, colas, prefix hit rate, temperatura y utilización. |
| [1:06:51](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=4011s) | **Priorizar optimizaciones y speculative decoding** | Se ordenan las palancas de optimización y se explica speculative decoding con modelos de draft, multi-token prediction y Eagle y DFlash. |
| [1:13:13](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=4393s) | **Cuantización de pesos y KV cache** | Se explica el impacto de FP8 y FP4 en memoria y cómputo, sus riesgos de precisión en secuencias largas y la dificultad de cuantizar el KV cache. |
| [1:16:24](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=4584s) | **Overhead de host, CUDA graphs y herramientas de profiling** | Se muestra cómo detectar cuellos de botella del CPU con temperatura, potencia, py-spy y Nsight, y cómo CUDA graphs reduce los lanzamientos de kernels. |
| [1:20:13](https://www.youtube.com/watch?v=ZUdIsRZhWXI&t=4813s) | **Hacia adelante: agentes, engines a medida y hardware nuevo** | Se anticipan los cambios de hardware heterogéneo, optimizaciones lossy y el rol creciente de los agentes en construir y operar sistemas de inferencia. |

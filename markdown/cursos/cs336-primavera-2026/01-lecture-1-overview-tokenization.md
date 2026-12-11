# Lecture 1: Overview, Tokenization

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 1 de 18 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=JuoVZkPBiKk)

## Resumen

Clase introductoria de CS336 (Stanford, 2026) sobre cómo construir modelos de lenguaje desde cero. Se presentan el equipo docente, la filosofía y la logística del curso, un panorama de las cinco unidades (basics, sistemas, scaling laws, datos y alineación) y el eficiencia como hilo conductor. La segunda mitad introduce la tokenización, desde enfoques por carácter, byte y palabra hasta el algoritmo Byte-Pair Encoding (BPE).

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Byte-Pair Encoding (BPE), tokenización, compression ratio, scaling laws, Chinchilla (20 tokens por parámetro), roofline analysis, operator fusion, mixture of experts, prefill y decode, speculative decoding, eficiencia, bitter lesson

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JuoVZkPBiKk) | **Presentación del equipo docente** | Percy, Tatsu, Marcel, Herman y Stephen se presentan y cuentan qué cambió en la tercera edición del curso. |
| [02:39](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=159s) | **Filosofía del curso y motivación** | Se explica por qué construir desde cero: las abstracciones son leaky y la investigación fundamental requiere entender todo el stack. |
| [04:43](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=283s) | **Modelos frontera y qué sí transfiere** | Los modelos frontera son carísimos y opacos; se distingue entre mecánica, mindset e intuiciones, y qué transfiere de escala chica a grande. |
| [09:25](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=565s) | **La bitter lesson y la eficiencia** | La interpretación correcta es que importan los algoritmos que escalan: la eficiencia como pregunta central de qué mejor modelo se puede hacer con un presupuesto. |
| [11:31](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=691s) | **Historia de los modelos de lenguaje** | Desde Shannon y los N-gram hasta redes neuronales, transformers, GPT-3, Chinchilla y el ecosistema de modelos abiertos. |
| [17:22](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=1042s) | **Del fine-tuning a los agentes** | Evolución de lo que se le pide a un LM y por qué los fundamentos (GPUs, optimización, transformer) siguen vigentes. |
| [19:28](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=1168s) | **Logística, assignments y política de IA** | Cinco assignments con unit tests y leaderboards, política de uso de AI con AGENTS.md, compute provisto por Modal y para quién es el curso. |
| [27:17](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=1637s) | **Basics: tokenización, arquitectura y entrenamiento** | Panorama de la primera unidad: tokenizer, variantes de transformer (MoE, atención lineal), optimizers como Muon, inicialización y estabilidad. |
| [35:48](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=2148s) | **Sistemas: recursos, kernels y paralelismo** | Resource accounting, roofline analysis, fusion y tiling en GPU, y colectivas para sharding en múltiples GPUs. |
| [41:39](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=2499s) | **Inferencia: prefill, decode y aceleración** | Fases de inferencia, cuello de botella de memoria en decode, speculative decoding, quantization, distillation y batching. |
| [45:24](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=2724s) | **Scaling laws y recetas de escalado** | Escalar con un scaling recipe, hyperparameter transfer, predictibilidad vs optimalidad y la regla de Chinchilla de ~20 tokens por parámetro. |
| [53:21](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=3201s) | **Datos: evaluación, curación y procesamiento** | Evaluación interna vs externa, fuentes de datos, cuestiones legales, filtrado, deduplicación, datos sintéticos y mid-training. |
| [1:00:25](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=3625s) | **Alineación y RL a escala** | Supervisión débil con PPO, GRPO o DPO, y los desafíos de sistemas del RL con rollouts e inferencia. |
| [1:03:06](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=3786s) | **Resumen: todo es eficiencia** | Se repasan sistemas, tokenización, arquitectura, datos y scaling laws como decisiones de eficiencia bajo recursos fijos. |
| [1:05:15](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=3915s) | **Tokenización: enfoques por carácter, byte y palabra** | Qué es un tokenizer, compression ratio y por qué los enfoques por carácter, byte y palabra son subóptimos. |
| [1:11:40](https://www.youtube.com/watch?v=JuoVZkPBiKk&t=4300s) | **Algoritmo Byte-Pair Encoding** | Implementación paso a paso de BPE con merges de pares frecuentes, encode/decode y cierre sobre las propiedades que debe tener cualquier reemplazo. |

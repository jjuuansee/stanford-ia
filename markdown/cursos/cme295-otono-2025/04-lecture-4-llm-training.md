# Lecture 4 - LLM Training

**CME295 — Transformers and Large Language Models (Otoño 2025)** · Clase 4 de 9 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=VlA_jt_3Qc4)

## Resumen

Clase 4 del curso CME295 sobre cómo se entrenan los LLMs. Cubre el preentrenamiento (datos, FLOPs, scaling laws y Chinchilla), las técnicas para entrenar a escala (data/model parallelism, ZeRO, flash attention, quantization y mixed precision), el supervised fine-tuning / instruction tuning, la evaluación de modelos y LoRA/QLoRA para fine-tuning eficiente.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** transfer learning, pre-training, FLOPs vs FLOPS, scaling laws / Chinchilla, data parallelism y ZeRO, flash attention (tiling), mixed precision training, SFT / instruction tuning, benchmarks y Chatbot Arena, LoRA, QLoRA / NF4

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VlA_jt_3Qc4) | **Logística del midterm y final** | Se explican fecha, formato, temas y reglas del midterm del 24 de octubre y del final del 10 de diciembre. |
| [04:16](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=256s) | **Repaso: mixture of experts y decoding** | Recap de la clase anterior: MoE denso y sparse, greedy decoding, beam search, sampling, temperature y KV cache. |
| [07:00](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=420s) | **Transfer learning y paradigma pre-training + tuning** | Se pasa de entrenar un modelo por tarea a preentrenar un LLM y luego adaptarlo a tareas específicas. |
| [10:42](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=642s) | **Pre-training: datos, tokens y FLOPs** | Qué es el preentrenamiento con next token prediction, qué datasets se usan (Common Crawl, código) y las notaciones FLOPs y FLOPS. |
| [16:40](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=1000s) | **Scaling laws y ley de Chinchilla** | Cómo mejora el desempeño con más compute, datos y parámetros, y la relación óptima de ~20 tokens por parámetro. |
| [22:03](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=1323s) | **Desafíos del pre-training y knowledge cutoff** | Costos enormes, impacto ambiental, fecha de corte del conocimiento, dificultad de editar conocimiento y riesgo de plagio. |
| [24:45](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=1485s) | **Memoria en GPU y data parallelism con ZeRO** | Qué se guarda en memoria al entrenar (activations, gradientes, estados de Adam) y cómo data parallelism y ZeRO reparten la carga entre GPUs. |
| [35:25](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=2125s) | **Model parallelism: expert, tensor y pipeline** | Se resumen las variantes de model parallelism que dividen el cómputo dentro de un mismo batch. |
| [38:02](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=2282s) | **Flash attention: HBM, SRAM y tiling** | Se aprovecha la jerarquía de memoria de la GPU para calcular attention exacto con menos lecturas/escrituras, usando tiling y recomputation. |
| [52:28](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=3148s) | **Quantization y mixed precision training** | Representaciones de punto flotante (FP32, FP16, BF16) y cómo entrenar en baja precisión manteniendo los pesos en alta precisión. |
| [1:02:19](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=3739s) | **Por qué hace falta fine-tuning (SFT)** | Un modelo preentrenado solo predice el siguiente token; se introduce supervised fine-tuning y su función de pérdida sobre la salida. |
| [1:09:08](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=4148s) | **Instruction tuning: datos y tamaños** | Composición de la mezcla de datos de SFT (tareas, diálogos, seguridad, datos sintéticos), órdenes de magnitud y ejemplo del teddy bear ya alineado. |
| [1:19:45](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=4785s) | **Desafíos de SFT: calidad y distribución** | Costo de datos de alta calidad, generalización fuera de distribución y efecto de la temperature en la variabilidad. |
| [1:26:11](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=5171s) | **Evaluación: benchmarks y Chatbot Arena** | Benchmarks como MMLU y GSM8K, entrenar en la test task, y limitaciones de Chatbot Arena y las preferencias de usuario; alineación y mid training. |
| [1:37:52](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=5872s) | **LoRA: fine-tuning de bajo rango** | Se congelan los pesos W0 y se entrenan matrices de bajo rango B y A; dónde aplicarlas, learning rate y batch size. |
| [1:44:54](https://www.youtube.com/watch?v=VlA_jt_3Qc4&t=6294s) | **QLoRA y cuantización NF4** | Se cuantizan los pesos congelados en formato NF4 con double quantization, manteniendo A y B en BF16 para ahorrar VRAM. |

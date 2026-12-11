# Lecture 1: Overview and Tokenization

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 1 de 17 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=SQ3fZ1sAqXI)

## Resumen

Clase introductoria de CS336 que explica la motivación del curso (entender los LLMs construyéndolos desde cero), el mindset de eficiencia y escalado, y un repaso de las cinco unidades: basics, sistemas, scaling laws, datos y alineación. La segunda parte cubre la logística y arranca con tokenización, comparando tokenizers por caracteres, bytes y palabras hasta implementar el algoritmo Byte Pair Encoding (BPE).

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** tokenización, Byte Pair Encoding (BPE), compression ratio, scaling laws, Chinchilla optimal, eficiencia de cómputo, bitter lesson, kernels y Triton, prefill y decode, speculative decoding, SFT, DPO y GRPO, filtrado y deduplicación de datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SQ3fZ1sAqXI) | **Presentación del equipo docente** | Percy, Tatsu y los TAs se presentan y comentan que esta edición del curso crece y se publica en YouTube. |
| [02:09](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=129s) | **Por qué construir modelos desde cero** | Se argumenta que los investigadores se desconectan de la tecnología por las abstracciones de prompting y que entenderla exige construirla. |
| [04:16](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=256s) | **Industrialización y límites de los modelos chicos** | Los modelos frontier son inaccesibles por costo y opacidad, y los modelos chicos pueden no ser representativos (FLOPs de attention vs MLP, capacidades emergentes). |
| [06:58](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=418s) | **Mecánica, mindset e intuiciones** | Se distinguen los tres tipos de conocimiento que el curso puede enseñar y cuáles se transfieren a escala. |
| [09:41](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=581s) | **La bitter lesson y la eficiencia** | Se aclara que lo que importa son algoritmos a escala y que el marco del curso es maximizar eficiencia dado un presupuesto de cómputo y datos. |
| [12:18](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=738s) | **Historia de los modelos de lenguaje** | Recorrido desde Shannon y los N-gram hasta seq2seq, Adam, attention, el transformer, GPT-3 y los modelos abiertos y cerrados. |
| [18:07](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=1087s) | **Lecturas ejecutables y preguntas iniciales** | Se muestra el formato de lecture como programa ejecutable y se responden dudas sobre los objetivos del curso. |
| [20:12](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=1212s) | **Logística: carga, assignments y cluster** | Se explican la dificultad del curso, los cinco assignments sin scaffolding, los leaderboards, el uso de herramientas de IA y el cluster de H100. |
| [26:38](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=1598s) | **Unidad Basics: tokenizer, arquitectura y training** | Se presenta el pipeline básico con BPE, las mejoras al transformer (SwiGLU, RoPE, RMSNorm, MoE) y el training con AdamW. |
| [33:30](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=2010s) | **Unidad Sistemas: kernels, paralelismo e inferencia** | Se cubren la jerarquía de memoria de la GPU, Triton, paralelismo de datos y de modelo, y las fases prefill y decode de inferencia. |
| [40:50](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=2450s) | **Unidad Scaling laws** | Se explica cómo ajustar curvas a experimentos chicos para elegir tamaño de modelo y la regla Chinchilla de 20 tokens por parámetro. |
| [44:29](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=2669s) | **Unidad Datos: evaluación y curación** | Se discuten evaluación, la calidad real de Common Crawl, la conversión de HTML a texto, el filtrado y la deduplicación. |
| [50:13](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=3013s) | **Unidad Alineación: SFT, preferencias y RL** | Se describe cómo pasar de un base model a uno útil con supervised fine-tuning, DPO, PPO y GRPO. |
| [55:27](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=3327s) | **Eficiencia como hilo conductor y preguntas** | Se resume cómo cada decisión de diseño responde a la eficiencia en un régimen limitado por cómputo, junto con dudas sobre dificultad y evaluación. |
| [1:00:18](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=3618s) | **Introducción a la tokenización** | Se define el tokenizer como mapeo entre strings y enteros y se exploran tokenizers reales, el GPT-2 y el compression ratio. |
| [1:05:06](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=3906s) | **Tokenización por caracteres, bytes y palabras** | Se muestran los problemas de cada enfoque: vocabulario grande, secuencias largas con compression ratio 1, y vocabulario no acotado. |
| [1:10:58](https://www.youtube.com/watch?v=SQ3fZ1sAqXI&t=4258s) | **Algoritmo Byte Pair Encoding** | Se explica y se recorre en código el entrenamiento de BPE mediante merges sucesivos de los pares más frecuentes, su encode y su resumen final. |

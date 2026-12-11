# Lecture 12 - Efficient Training, Shikhar Murty

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 13 de 23 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=UVX7SYGCKkA)

## Resumen

Clase de Stanford CS224N sobre cómo entrenar modelos grandes en GPUs sin que se acabe la memoria. Cubre mixed precision training (FP16, BF16), paralelismo de datos con DDP y los estados de ZeRO y FSDP, y cierra con parameter efficient fine-tuning, en particular LoRA, junto con un flowchart práctico para proyectos finales.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** FP32, FP16 y BFloat16, mixed precision training, master weights, gradient scaling, DistributedDataParallel (DDP), all-reduce, reduce-scatter y all-gather, ZeRO stages 1, 2 y 3, FSDP, activation checkpointing, parameter efficient fine-tuning (PEFT), LoRA (low-rank adaptation), rank y alpha en LoRA

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=UVX7SYGCKkA) | **Anuncios y milestone del proyecto final** | Se avisa que salen las notas de la propuesta y se describe el milestone del proyecto, que vale 5% y tiene dos páginas de máximo. |
| [01:40](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=100s) | **Representación numérica: FP32 y FP16** | Se repasa cómo se guardan los números en la computadora, cuántos bytes ocupa cada parámetro en FP32 y qué cambia al pasar a FP16 en rango y precisión. |
| [04:20](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=260s) | **Problemas de rango y precisión en FP16** | Se explica que FP16 lleva a gradientes que se redondean a cero o a NaN por su rango chico y a errores de redondeo por la menor precisión, con ejemplos de epsilon y smallest normal. |
| [06:25](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=385s) | **Mixed precision con master weights y gradient scaling** | Se presenta el esquema de mantener una copia FP32 de los pesos para las actualizaciones y escalar la loss para que los gradientes no caigan a cero, con la implementación en PyTorch. |
| [09:35](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=575s) | **BFloat16 como alternativa sin gradient scaling** | Se muestra que BFloat16 mantiene el rango de FP32 con menos precisión, lo que elimina el scaling, y se comparan tiempos y memoria al fine-tunear DistilBERT. |
| [13:53](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=833s) | **Memoria en GPU y DDP con all-reduce** | Se desglosa la memoria de parámetros, gradientes y estados de Adam, y se explica DDP: cada GPU procesa un slice de datos y sincroniza gradientes con all-reduce. |
| [18:12](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1092s) | **ZeRO etapas 1 y 2: sharding de optimizer y gradientes** | Se muestra cómo cada GPU guarda solo una parte del estado del optimizador y de los gradientes usando reduce-scatter y all-gather, con el mismo costo de comunicación que DDP. |
| [28:19](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1699s) | **ZeRO etapa 3 y FSDP: sharding de parámetros** | Se explica cómo fragmentar también los parámetros del modelo, lo que obliga a hacer all-gather en cada forward y backward y agrega overhead de comunicación. |
| [35:13](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=2113s) | **Activaciones y flowchart para fine-tuning con GPUs** | Se agregan las activaciones a la cuenta de memoria, que escalan con el batch size, y se presenta el flowchart de decisión: mixed precision, batch size 1, ZeRO 2 o 3 y, si no alcanza, PEFT. |
| [37:51](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=2271s) | **Motivación de PEFT: costo, ambiente y concentración** | Se argumenta a favor de la eficiencia por el costo de entrenar modelos grandes, su impacto ambiental y el riesgo de que pocos actores definan los modelos. |
| [42:37](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=2557s) | **Full fine-tuning frente a PEFT** | Se recapitula el fine-tuning completo y la idea de PEFT: actualizar solo un subconjunto chico de parámetros, almacenar ese delta en disco y mantener buena generalización. |
| [45:11](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=2711s) | **LoRA: matrices de bajo rango A y B** | Se presenta LoRA como una actualización W0 más el producto BA de matrices de rango R, con alpha como balance entre conocimiento previo y nuevo, y se muestra cómo se implementa en el forward. |
| [50:20](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3020s) | **Comparación de métodos PEFT y dónde aplicar LoRA** | Se comparan LoRA, adapters y BitFit en accuracy y cantidad de parámetros, y se recomienda aplicar LoRA a las matrices de query y value con rank 8 y alpha 1. |
| [52:29](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3149s) | **Recap y reglas prácticas para proyectos** | Se resume el flowchart completo: mixed precision siempre, batch size 1, ZeRO 2 por defecto, ZeRO 3 y LoRA cuando no alcanza la memoria, con la aclaración de que aplica solo con varias GPUs. |
| [55:03](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3303s) | **Overlap de comunicación y unidades de sharding en FSDP** | Se explica con un diagrama cómo se solapan los all-gather con forward y backward, y por qué el sharding policy depende de la arquitectura. |
| [1:01:22](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3682s) | **Caching de parámetros en FSDP y cierre** | Se responde una pregunta sobre si FSDP guarda en caché los pesos entre forward y backward, y se cierra la clase con agradecimientos. |

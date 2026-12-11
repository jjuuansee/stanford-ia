# Lecture 11: Scaling laws 2

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 11 de 17 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=OSYuUqGBQxw)

## Resumen

Segunda y última clase sobre scaling laws, centrada en casos de estudio de cómo los constructores de modelos reales (Cerebras-GPT, MiniCPM, DeepSeek, Llama 3, Hunyuan, MiniMax) usan scaling laws para elegir hiperparámetros y tamaños de datos/modelo. En la segunda parte se deriva mu P a partir de condiciones sobre activaciones y actualizaciones, y se revisa evidencia empírica de qué tan bien transfiere el learning rate entre anchos.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Chinchilla, mu P (maximal update parameterization), Learning rate por capa, Warmup-Stable-Decay (WSD), Batch size crítico, Análisis isoFLOPs, Ratio tokens/parámetros, Inicialización 1/sqrt(fanin), Transferencia de hiperparámetros, Escalado de width

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=OSYuUqGBQxw) | **Introducción y motivación de la clase** | Se plantean las preguntas sobre si los scaling laws funcionan en la práctica y se anuncia el plan: casos de estudio de modelos reales y una derivación de mu P. |
| [05:18](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=318s) | **Cerebras-GPT y validación de mu P** | Cerebras-GPT escala modelos de 0.1 a 13B con mu P y muestra un escalado más predecible que con parametrización estándar, usando modelos proxy de 40M para el hyperparameter search. |
| [10:37](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=637s) | **MiniCPM: mu P y batch size crítico** | MiniCPM usa mu P para mantener estable el learning rate óptimo al escalar y ajusta una ley para el batch size óptimo en función de la loss objetivo. |
| [18:37](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=1117s) | **Schedule WSD para Chinchilla en una corrida** | Se explica por qué el cosine schedule impide reutilizar checkpoints y cómo el schedule warmup-stable-decay permite hacer análisis de datos en casi una sola corrida. |
| [25:34](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=1534s) | **Chinchilla en MiniCPM y ratio de tokens** | MiniCPM replica métodos 1 y 3 de Chinchilla y obtiene ratios de tokens por parámetro mucho mayores a 20, indicando que la regla de 20x no es una restricción fuerte. |
| [29:15](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=1755s) | **Preguntas sobre mu P y la fase de decay** | Se aclara que mu P cambia la inicialización y los learning rates por capa, y se discute por qué la fase de cool down aporta la mayor parte de la ganancia en loss. |
| [31:54](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=1914s) | **DeepSeek LLM: learning rate y batch size** | DeepSeek no usa mu P y ajusta scaling laws directamente sobre batch size y learning rate óptimos, además de usar un schedule WSD de dos fases de decay. |
| [36:10](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=2170s) | **DeepSeek: isoFLOPs y predicción de pérdida** | El análisis de isoFLOPs de DeepSeek queda muy limpio y permite predecir la loss de los modelos de 7B y 67B desde corridas mucho más chicas. |
| [38:55](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=2335s) | **Preguntas sobre replicación en modelos frontera** | Se discute si los laboratorios rehacen estos análisis y se nota que los papers recientes publican cada vez menos detalles de escalado. |
| [39:58](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=2398s) | **Llama 3, Hunyuan y MiniMax-01** | Se repasan los escalados recientes: ratios cercanos a 40 y 96 tokens por parámetro en Llama 3 y Hunyuan, conversión de NLL a accuracy, y justificación de arquitectura híbrida de atención lineal en MiniMax. |
| [46:21](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=2781s) | **Recapitulación de ingredientes comunes** | Se resumen los elementos compartidos: mu P o learning rates supuestos estables, WSD, análisis isoFLOPs y escalado de batch size y learning rate. |
| [48:27](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=2907s) | **Derivación de mu P: inicialización** | Partiendo de que las activaciones deben mantenerse de orden 1 al crecer el ancho, se deriva en una red lineal profunda la inicialización 1/sqrt(fanin). |
| [57:20](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=3440s) | **Derivación de mu P: learning rates** | Exigiendo que las actualizaciones de activación sean de orden 1, se obtiene el learning rate fanout/fanin para SGD y 1/fanin para Adam, y se compara con la parametrización estándar y Cerebras-GPT. |
| [1:06:10](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=3970s) | **Preguntas sobre supuestos de mu P** | Se discuten las suposiciones de arquitectura (red lineal, no linealidades) y por qué un learning rate global como el de DeepSeek obliga a achicarlo con la escala. |
| [1:09:49](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=4189s) | **Evidencia empírica y robustez de mu P** | Un estudio de ablations muestra que el learning rate transfiere entre anchos con distintas activaciones, batch sizes e inicializaciones, pero falla con learnable gains, optimizadores como Lion y weight decay fuerte. |
| [1:17:12](https://www.youtube.com/watch?v=OSYuUqGBQxw&t=4632s) | **Cierre: cómo se escala en la práctica** | Se resume que en la práctica se fijan hiperparámetros con scaling laws, se usa mu P o se asume estabilidad, y se emplean schedules como WSD para reducir costo. |

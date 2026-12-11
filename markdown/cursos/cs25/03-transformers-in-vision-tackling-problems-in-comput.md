# Transformers in Vision: Tackling problems in Computer Vision

**CS25 — Transformers United** · Clase 3 de 50 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=BP5CM0YxbP8)

## Resumen

Lucas Beyer presenta el Vision Transformer (ViT), que aplica la arquitectura transformer directamente a imágenes cortándolas en parches. Explica por qué escalar el pretraining supervisado con más datos y modelos mejora la representación visual, y cómo ese escalado y la menor ingeniería manual en la arquitectura dan ventaja a los transformers frente a las CNN.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Vision Transformer (ViT), Patch embeddings, Position embeddings aprendidos, Self-attention, Pretraining supervisado a escala, Transfer learning y fine-tuning, Few-shot learning, Benchmark VTAB, BiT (Big Transfer) y ResNet, Duplicados entre train y test, Complejidad cuadrática de la atención, Sesgos inductivos vs. menor diseño manual, MLP-Mixer

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=BP5CM0YxbP8) | **Introducción: representación visual general y motivación** | Se plantea el objetivo de encontrar una representación visual general que sirva para muchas tareas, con la visión de robots que aprendan del mundo. |
| [01:40](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=100s) | **Intuición: aprender de pocos ejemplos** | Con ejemplos de clasificación de flores, imágenes satelitales y conteo, se muestra lo que significa generalizar desde pocas muestras. |
| [03:48](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=228s) | **Benchmark VTAB y terminología de transfer** | Se describe el benchmark VTAB con 19 tareas, cómo se mide el progreso y qué significan pretraining, upstream, downstream y fine-tuning. |
| [06:55](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=415s) | **Pretraining auto-supervisado y semi-supervisado** | Se comparan los resultados de self-supervised y semi-supervised learning frente al pretraining supervisado en VTAB. |
| [08:31](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=511s) | **Escalado supervisado: paciencia, datos y modelo** | Se muestra que escalar a la vez datos web con etiquetas ruidosas y modelos ResNet grandes, con paciencia, mejora la transferencia y la robustez. |
| [13:46](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=826s) | **Preguntas sobre pesos, BiT y learning rate** | La audiencia pregunta por la memorización de los pesos, la interpretación de los BiT, y los saltos de la curva por el schedule de learning rate escalonado. |
| [20:33](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=1233s) | **Pretraining sintético, memorización y prototypical networks** | Se discute si el pretraining con imágenes sintéticas puede reemplazar al dataset real y si los modelos se comportan como prototypical networks. |
| [23:40](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=1420s) | **Duplicados entre pretraining y test sets** | Se explica el riesgo de duplicados entre el pretraining y los datasets de test, y cómo el equipo los detecta y elimina con un pipeline propio. |
| [25:14](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=1514s) | **De CNNs a transformers: la arquitectura ViT** | Se describe cómo se pasa de CNN a transformers en visión, cortando la imagen en parches proyectados linealmente y tratándolos como tokens con class token y position embeddings. |
| [28:23](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=1703s) | **ViT vs. ResNet según la cantidad de datos** | Con pocos datos el ViT rinde peor que los ResNet, pero con datasets muy grandes y modelos grandes los supera. |
| [30:28](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=1828s) | **Orden de los patches y position embeddings aprendidos** | Se muestra que los position embeddings aprendidos recuperan la vecindad espacial sin información explícita, y que barajar el orden empeora el rendimiento. |
| [35:07](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=2107s) | **Atención en ConvNets y modelos híbridos** | Se comparan las non-local networks y la atención sobre ResNets con los ViT, y se presenta el modelo híbrido con las primeras capas de ResNet y luego transformer. |
| [39:45](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=2385s) | **Position embeddings en alta resolución y convoluciones de entrada** | Se explica cómo interpolar los position embeddings al subir la resolución, y se menciona la propuesta de reemplazar la proyección lineal de parches por convoluciones tempranas. |
| [43:57](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=2637s) | **Cómo escalar el transformer: ancho, profundidad y patch size** | Se analiza qué dimensiones escalar mejor (MLP, patch size, profundidad, ancho), y por qué escalar todo junto resulta más simple y eficiente. |
| [46:29](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=2789s) | **Costo cuadrático de la self-attention** | Se analiza que la self-attention escala cuadráticamente con la cantidad de tokens y se muestra en la práctica que con imágenes típicas el costo de inferencia todavía no es un problema. |
| [48:07](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=2887s) | **Campo receptivo de las cabezas de atención** | Se muestra que las capas tempranas mezclan cabezas locales y globales, mientras que las capas profundas atienden de forma global. |
| [49:41](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=2981s) | **Decisión de la audiencia y objetos en bordes de patches** | Se elige seguir con preguntas y se discute si un objeto cortado entre parches afecta el rendimiento, con el argumento de que el pretraining masivo y las augmentations lo mitigan. |
| [53:57](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=3237s) | **Sesgos inductivos y menor diseño manual** | Se debate si conviene incluir localidad y traslación como sesgos, y se defiende que con muchos datos es mejor que el modelo aprenda esas propiedades por sí mismo. |
| [58:13](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=3493s) | **Escalado final: dataset de 3.000M y modelo gigante** | Se presentan los resultados de escalar ViT con un dataset de 3.000 millones de imágenes y un modelo enorme, con mejoras en ImageNet y en few-shot. |
| [1:02:56](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=3776s) | **MLP-Mixer: reemplazar self-attention por MLP** | Se presenta una variante que reemplaza la self-attention por MLP, que con datasets grandes sigue creciendo y supera al transformer en los experimentos. |
| [1:05:35](https://www.youtube.com/watch?v=BP5CM0YxbP8&t=3935s) | **Tamaño de modelos en visión vs. lenguaje y cierre** | Se comparan el tamaño de modelos de visión y de lenguaje por parámetros y por cómputo, y se cierra la charla con agradecimientos. |

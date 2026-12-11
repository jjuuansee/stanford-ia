# DeepMind's Perceiver and Perceiver IO: new data family architecture

**CS25 — Transformers United** · Clase 6 de 50 · 58 min · [Ver en YouTube](https://www.youtube.com/watch?v=wTZ3o36lXoQ)

## Resumen

Charla de DeepMind sobre Perceiver y Perceiver IO, arquitecturas que usan cross-attention sobre un conjunto pequeño de latentes para que el costo escale linealmente con el tamaño de la entrada. Se muestran resultados en ImageNet, modelado de lenguaje sin tokenizador y optical flow, con la idea de lograr modelos de propósito general para múltiples modalidades.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** arquitecturas de propósito general, inductive bias, complejidad cuadrática de self-attention, cross-attention con latentes, receptive field de ConvNets vs atención global, positional encodings de Fourier, weight sharing en profundidad, Perceiver IO y queries de salida, tokenización vs byte-level, masked language modeling, optical flow, modalidades múltiples

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wTZ3o36lXoQ) | **Motivación: arquitecturas de propósito general** | Se argumenta que diseñar inductive biases a mano para cada modalidad sensorial no escala, y que conviene una arquitectura unificada tipo caja negra. |
| [02:43](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=163s) | **Transformers: ventajas y costo cuadrático** | Se describen los sesgos generales de los transformers (no localidad, posición como feature) y el problema de escalado cuadrático en input y profundidad. |
| [04:48](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=288s) | **Localidad de ConvNets vs atención global** | Se analiza qué inputs pueden verse entre sí según la profundidad, mostrando que en ResNet-50 los píxeles de los bordes nunca interactúan. |
| [07:55](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=475s) | **Idea central de Perceiver: latentes y cross-attention** | Se reemplaza la self-attention sobre la entrada por cross-attention contra un array latente aprendido, logrando complejidad lineal en el input. |
| [12:10](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=730s) | **Preguntas sobre latentes y cross-attention** | Se aclara que solo la query se reemplaza por latentes aprendidos, por qué la matriz se vuelve rectangular y cómo se asignan los puntos a los clusters. |
| [16:16](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=976s) | **Arquitectura: latent transformer, cross-attends y weight sharing** | Se explica el procesamiento en el espacio latente, los cross-attends repetidos, el weight sharing en profundidad y los encodings posicionales de Fourier 2D. |
| [20:26](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1226s) | **Comparación con ViT, DETR y slot attention** | Se contrasta el enfoque con Vision Transformers basados en patches y con otros trabajos que usan cross-attention en visión, como DETR y slot attention. |
| [23:03](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1383s) | **Preguntas sobre residuales y cross-attention** | Se discute el rol de las conexiones residuales en las cross-attention repetidas y su importancia para la estabilidad de la arquitectura. |
| [26:44](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1604s) | **Resultados en ImageNet y sensibilidad al orden** | Se presentan resultados comparables a ResNet-50 y ViT en ImageNet, y el experimento de ImageNet permutado para medir la dependencia de la estructura espacial. |
| [29:22](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1762s) | **Frecuencias de Fourier y criterio de Nyquist** | Se responde por qué las frecuencias de los encodings llegan hasta Nyquist y cómo esto evita el aliasing en la representación posicional. |
| [30:55](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1855s) | **Multimodalidad y encodings posicionales aprendidos** | Se explica cómo combinar video y audio con position encodings específicos por modalidad, y qué implica usar dimensionalidades distintas de posición. |
| [36:16](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2176s) | **Attention vs convoluciones y dominios generales** | Se debate si conviene reemplazar capas de atención por convoluciones en visión y se argumenta que el objetivo es la generalidad entre dominios. |
| [39:54](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2394s) | **Perceiver IO: decodificación con queries de salida** | Se describe el decoder con queries que codifican la semántica de cada punto de salida, lo que permite tareas densas, autoencoding multimodal y clasificación multitarea. |
| [43:03](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2583s) | **Lenguaje sin tokenizador: masked language modeling** | Se presenta el modelado de lenguaje a nivel byte, sus ventajas frente a la tokenización y la comparación con BERT en igualdad de FLOPs. |
| [47:22](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2842s) | **Mapas de atención y optical flow** | Se muestran patrones de atención aprendidos en texto y luego la aplicación a optical flow con un método simple que logra resultados de estado del arte. |
| [53:11](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3191s) | **Métricas y datasets de optical flow** | Se aclara qué son Sintel clean/final y KITTI, cómo se obtiene el ground truth en cada uno y por qué se entrena en datos sintéticos. |
| [55:17](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3317s) | **Conclusiones: generalidad vs velocidad** | Se resume que los Perceivers funcionan como reemplazo de transformers en varios dominios, con el trade-off entre generalidad y eficiencia en dominios específicos. |
| [57:22](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3442s) | **Preguntas finales: aplicaciones, límites y datos chicos** | Se discuten los próximos pasos, los límites con datasets pequeños, el entrenamiento multimodal conjunto y el uso con datos tabulares. |

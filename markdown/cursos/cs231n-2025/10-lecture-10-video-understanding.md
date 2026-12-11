# Lecture 10: Video Understanding

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 10 de 18 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=wElqklprhPE)

## Resumen

Clase invitada de Ruohan Gao sobre video understanding: cómo pasar de clasificación de imágenes a video, tratando el tiempo como una dimensión extra. Recorre arquitecturas (single-frame, late/early/slow fusion, 3D CNNs, two-stream, RNNs, non-local blocks, I3D), datasets y tareas de localización, y cierra con audio, eficiencia, video egocéntrico y LLMs.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** video como volumen T×H×W, single-frame CNN baseline, late fusion, early fusion, slow fusion / 3D convolution, temporal shift invariance, C3D, optical flow, two-stream network, recurrent convolutional network, non-local block (self-attention 3D), I3D (inflation de pesos 2D), audio-visual source separation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wElqklprhPE) | **Presentación del invitado y repaso de tareas en imágenes** | Se presenta a Ruohan Gao y se repasan clasificación, segmentación y detección en imágenes 2D como punto de partida hacia video. |
| [02:49](https://www.youtube.com/watch?v=wElqklprhPE&t=169s) | **Qué es video y clasificación de video** | El video se define como imagen 2D más dimensión temporal (T×H×W), y la clasificación de video se centra sobre todo en reconocer acciones. |
| [05:30](https://www.youtube.com/watch?v=wElqklprhPE&t=330s) | **Tamaño del video y entrenamiento sobre clips** | Los videos son enormes, así que se reducen espacial y temporalmente y se entrena sobre clips cortos, promediando las predicciones de varios clips en inferencia. |
| [08:16](https://www.youtube.com/watch?v=wElqklprhPE&t=496s) | **Baseline single-frame CNN y muestreo de frames** | Aplicar un clasificador de imágenes por frame y promediar es un baseline muy fuerte, con el desafío de cómo muestrear los frames. |
| [11:05](https://www.youtube.com/watch?v=wElqklprhPE&t=665s) | **Late fusion: concatenación y pooling** | Se fusionan features de cada frame al final con MLP o pooling temporal, a costa de muchos parámetros o de perder información de movimiento. |
| [16:00](https://www.youtube.com/watch?v=wElqklprhPE&t=960s) | **Early fusion y sus límites** | Colapsar toda la información temporal en la primera convolución 2D captura movimiento temprano pero pide demasiado a una sola capa. |
| [18:12](https://www.youtube.com/watch?v=wElqklprhPE&t=1092s) | **Slow fusion y 3D convolution** | Las convoluciones y pooling 3D fusionan espacio y tiempo gradualmente, y se comparan receptive fields con un ejemplo numérico de late, early y 3D CNN. |
| [26:06](https://www.youtube.com/watch?v=wElqklprhPE&t=1566s) | **Invarianza temporal y filtros 3D** | A diferencia de early fusion, el filtro 3D desliza en el tiempo y logra temporal shift invariance; se visualizan filtros que aprenden movimiento. |
| [32:01](https://www.youtube.com/watch?v=wElqklprhPE&t=1921s) | **Dataset Sports-1M y comparación de modelos** | En Sports-1M el single-frame rinde muy bien y la 3D CNN mejora apenas un 2-3%. |
| [35:30](https://www.youtube.com/watch?v=wElqklprhPE&t=2130s) | **C3D: el VGG de las 3D CNNs** | C3D replica VGG en 3D y sirvió como feature extractor preentrenado, pero es muy costosa en GFLOPs. |
| [39:50](https://www.youtube.com/watch?v=wElqklprhPE&t=2390s) | **Movimiento y optical flow: two-stream network** | Se motiva separar apariencia y movimiento, usando optical flow en un stream temporal junto con un stream de apariencia, y el motion stream rinde sorprendentemente bien. |
| [45:39](https://www.youtube.com/watch?v=wElqklprhPE&t=2739s) | **Estructura temporal larga con RNNs y recurrent convolution** | Se combinan CNNs con RNN/LSTM, y luego se reemplazan las multiplicaciones matriciales por convoluciones 2D en una red recurrente convolucional, limitada por su lentitud. |
| [51:22](https://www.youtube.com/watch?v=wElqklprhPE&t=3082s) | **Self-attention en video y non-local blocks** | Se lleva self-attention a 3D como non-local block, paralelizable, que se inserta en 3D CNNs existentes. |
| [54:12](https://www.youtube.com/watch?v=wElqklprhPE&t=3252s) | **I3D: inflar arquitecturas y pesos 2D** | Se infla una CNN 2D a 3D copiando y dividiendo los pesos por Kt, reutilizando preentrenamiento de imágenes, y se mencionan video transformers y progreso en Kinetics-400. |
| [59:16](https://www.youtube.com/watch?v=wElqklprhPE&t=3556s) | **Visualización y localización temporal de acciones** | Se visualizan modelos de video con gradient ascent y se presentan temporal action localization y spatio-temporal detection. |
| [1:02:46](https://www.youtube.com/watch?v=wElqklprhPE&t=3766s) | **Audio y video: separación de fuentes** | Se incorpora el audio como modalidad, con separación de fuentes guiada visualmente y modelos audio-visuales basados en transformers. |
| [1:05:28](https://www.youtube.com/watch?v=wElqklprhPE&t=3928s) | **Video eficiente, egocéntrico y LLMs** | Se cubren muestreo de clips y selección de modalidad para eficiencia, video egocéntrico multicanal y foundation models de video conectados a LLMs. |

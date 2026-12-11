# Lecture 9: Object Detection, Image Segmentation, Visualizing

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 9 de 18 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=PTypu6GqEd4)

## Resumen

Clase de CS231N que repasa los Vision Transformers y sus optimizaciones (pre-norm, RMSNorm, SwiGLU, mixture of experts) y luego recorre las tareas centrales de visión: segmentación semántica, detección de objetos e instance segmentation. Cierra con técnicas de visualización y comprensión de redes como saliency maps, CAM y Grad-CAM.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Vision Transformer (ViT), class token, positional embedding, mixture of experts, fully convolutional networks, U-Net, transposed convolution, R-CNN y region proposals, YOLO, DETR (object queries), Mask R-CNN, saliency maps, Grad-CAM

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PTypu6GqEd4) | **Repaso de transformers y vision transformers** | Se recuerda la arquitectura encoder-decoder, la comparación con RNNs y convoluciones, y cómo un ViT divide la imagen en patches con positional embedding. |
| [05:32](https://www.youtube.com/watch?v=PTypu6GqEd4&t=332s) | **Clasificación con ViT: class token y pooling** | Se explican las dos formas de obtener probabilidades de clase: un class token aprendible o un pooling sobre los tokens de salida, entrenado con cross-entropy. |
| [08:46](https://www.youtube.com/watch?v=PTypu6GqEd4&t=526s) | **Optimizaciones: pre-norm, RMSNorm, SwiGLU, MoE** | Se presentan los ajustes que estabilizan el entrenamiento y mejoran los transformers modernos, incluyendo layer norm antes de attention y mixture of experts con routing. |
| [13:45](https://www.youtube.com/watch?v=PTypu6GqEd4&t=825s) | **Preguntas sobre MoE y layer norm** | Se responde sobre qué aprenden los expertos, si su número es un hyperparameter y por qué mover el layer norm preserva la función identidad. |
| [15:48](https://www.youtube.com/watch?v=PTypu6GqEd4&t=948s) | **Tareas centrales de visión y por qué importan** | Se presenta el panorama de clasificación, segmentación y detección, y la importancia de la visualización en aplicaciones como la médica. |
| [17:23](https://www.youtube.com/watch?v=PTypu6GqEd4&t=1043s) | **Segmentación semántica y redes fully convolutional** | Se pasa de clasificar pixel por pixel con patches a redes fully convolutional con downsampling y upsampling, entrenadas con softmax loss por pixel. |
| [25:17](https://www.youtube.com/watch?v=PTypu6GqEd4&t=1517s) | **Upsampling, transposed convolution y U-Net** | Se explican nearest neighbor, bed of nails, max unpooling y la convolución transpuesta aprendible, y la U-Net con skip connections del encoder al decoder. |
| [32:51](https://www.youtube.com/watch?v=PTypu6GqEd4&t=1971s) | **Detección de objetos: de un objeto a muchos** | Se plantea la detección con multi-task loss para un objeto y por qué no escala con múltiples objetos ni con sliding window. |
| [37:43](https://www.youtube.com/watch?v=PTypu6GqEd4&t=2263s) | **R-CNN, Fast R-CNN y region proposal networks** | Se muestra cómo los region proposals y el cómputo compartido de features sobre la imagen completa aceleran la detección, con una RPN que propone cajas. |
| [44:19](https://www.youtube.com/watch?v=PTypu6GqEd4&t=2659s) | **Detectores de una etapa: YOLO** | Se explica YOLO, que divide la imagen en una grilla y predice cajas y probabilidades de clase en una sola pasada, con non-maximum suppression. |
| [49:05](https://www.youtube.com/watch?v=PTypu6GqEd4&t=2945s) | **DETR: detección con transformers y object queries** | Se describe DETR con encoder, decoder y queries aprendibles que producen clase y caja, más preguntas sobre queries, clases nuevas y cantidad de objetos. |
| [58:04](https://www.youtube.com/watch?v=PTypu6GqEd4&t=3484s) | **Instance segmentation con Mask R-CNN** | Se extiende R-CNN con una rama adicional que predice la máscara a nivel pixel de cada objeto detectado y se mencionan usos industriales. |
| [1:01:46](https://www.youtube.com/watch?v=PTypu6GqEd4&t=3706s) | **Visualización de filtros y saliency maps** | Se visualizan los filtros de las primeras capas y se calcula el gradiente del score de clase respecto de los pixeles para ver cuáles importan. |
| [1:07:07](https://www.youtube.com/watch?v=PTypu6GqEd4&t=4027s) | **CAM, Grad-CAM y atención en ViTs** | Se explican los class activation maps sobre la última capa convolucional, su extensión Grad-CAM con gradientes, y que los ViTs ya traen mapas de atención. |

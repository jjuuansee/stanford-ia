# Lecture 6: CNN Architectures

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 6 de 18 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=aVJy4O5TOk8)

## Resumen

Clase de Stanford CS231N sobre cómo armar y entrenar CNNs. Primero repasa las capas (normalización, dropout, activaciones), arquitecturas clásicas como VGG y ResNet y la inicialización de pesos. Después cubre el entrenamiento: preprocesamiento, data augmentation, transfer learning y selección de hiperparámetros.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Layer normalization, Dropout, Activaciones (sigmoid, ReLU, GELU), Receptive field, Residual connections (ResNet), Kaiming initialization, Data augmentation, Test time augmentation, Transfer learning y fine-tuning, Random search de hiperparámetros, Overfit en una muestra pequeña

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=aVJy4O5TOk8) | **Introducción y plan de la clase** | Se presenta el instructor y se divide la clase en cómo construir CNNs y cómo entrenarlas. |
| [01:09](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=69s) | **Repaso de capas convolucionales y pooling** | Se recuerda cómo funcionan los filtros de convolución, el max/average pooling y las capas fully connected. |
| [03:45](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=225s) | **Capas de normalización: LayerNorm y variantes** | Se explica el esquema de normalizar y luego aplicar scale y shift aprendibles, y cómo difieren LayerNorm, BatchNorm, InstanceNorm y GroupNorm en el cálculo de estadísticas. |
| [09:33](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=573s) | **Dropout como regularización** | Se describe cómo dropout apaga activaciones al azar en training, por qué ayuda a generalizar y cómo se escala en test time. |
| [16:00](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=960s) | **Funciones de activación: sigmoid, ReLU, GELU** | Se muestra el problema de gradientes chicos de sigmoid y cómo ReLU, GELU y SELU lo mejoran. |
| [22:06](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=1326s) | **Arquitecturas: AlexNet y VGG** | Se comparan AlexNet y VGG y se justifica el uso de convoluciones 3x3 apiladas por su receptive field y menos parámetros. |
| [29:05](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=1745s) | **ResNets y conexiones residuales** | Se explica por qué redes más profundas rendían peor y cómo los residual blocks facilitan la optimización. |
| [41:45](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=2505s) | **Inicialización de pesos y Kaiming** | Se muestra cómo pesos muy chicos o muy grandes hacen colapsar o explotar las activaciones y se presenta Kaiming initialization. |
| [49:12](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=2952s) | **Preprocesamiento de datos de imágenes** | Se normaliza la imagen restando la media y dividiendo por la desviación estándar, a menudo usando los valores de ImageNet. |
| [50:16](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=3016s) | **Data augmentation** | Se revisan flips, random resized crop, test time augmentation, color jitter y cutout como formas de regularizar. |
| [58:06](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=3486s) | **Transfer learning y fine-tuning** | Se explica cómo reutilizar un modelo preentrenado en ImageNet, congelando capas o haciendo fine-tuning según cantidad de datos y similitud del dominio. |
| [1:07:06](https://www.youtube.com/watch?v=aVJy4O5TOk8&t=4026s) | **Debugging e hiperparámetros** | Se recomienda overfittear una muestra chica, buscar learning rates, leer curvas de loss y accuracy, y usar random search en vez de grid search. |

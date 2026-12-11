# Statistical Learning: 10.R.2 Convolutional Neural Networks in R

**STATS-R — Statistical Learning with R** · Clase 76 de 104 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=cVtL_ITG8po)

## Resumen

El video muestra cómo construir una red convolucional (CNN) en R con Keras para clasificar las 100 clases de imágenes de CIFAR-100, y discute el accuracy de unos 46% y el estado del arte cercano al 75%. Después usa ResNet-50, un modelo preentrenado con ImageNet, para clasificar fotos propias y analiza sus aciertos y errores.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** CNN (red convolucional), CIFAR-100, One-hot encoding, Filtros convolucionales 3x3, Max pooling, Dropout, Softmax, Accuracy, Modelos preentrenados, ResNet-50, ImageNet, Top-k predicciones, Keras Sequential

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=cVtL_ITG8po) | **Carga de CIFAR-100 y dimensiones de los datos** | Se cargan las 50.000 imágenes de entrenamiento de CIFAR-100, de 32x32 pixeles con tres canales de color, y se revisa la estructura del array de entrada. |
| [01:07](https://www.youtube.com/watch?v=cVtL_ITG8po&t=67s) | **One-hot encoding de la variable respuesta** | La respuesta categórica se convierte en una matriz binaria de 100 columnas, y se explica el término one-hot frente a las variables dummy de estadística. |
| [01:38](https://www.youtube.com/watch?v=cVtL_ITG8po&t=98s) | **Visualización de imágenes de entrenamiento** | Se muestran 25 imágenes aleatorias de CIFAR-100 con el paquete JPEG y plot as raster, y se describen las clases como plantas, animales y objetos. |
| [02:41](https://www.youtube.com/watch?v=cVtL_ITG8po&t=161s) | **Filtros convolucionales y max pooling en Keras** | Se define la arquitectura secuencial con capas convolucionales de filtros 3x3 y capas de max pooling que reducen a la mitad cada dimensión. |
| [04:16](https://www.youtube.com/watch?v=cVtL_ITG8po&t=256s) | **Capas apiladas, dropout y cantidad de parámetros** | Se repiten bloques de convolución y pooling, se suman capas de dropout como regularización y el modelo llega a cerca de un millón de parámetros. |
| [05:21](https://www.youtube.com/watch?v=cVtL_ITG8po&t=321s) | **Capas densas finales y salida softmax** | La red termina con capas densas de 1.024 y 512 unidades y una salida de 100 neuronas con softmax para las 100 clases. |
| [05:52](https://www.youtube.com/watch?v=cVtL_ITG8po&t=352s) | **Entrenamiento lento y corte antes de terminar** | El entrenamiento tarda mucho por la cantidad de capas y parámetros, así que el docente lo detiene durante la primera época y explica que con 30 épocas se llegaría a un resultado mejor. |
| [06:22](https://www.youtube.com/watch?v=cVtL_ITG8po&t=382s) | **Accuracy de 46% y comparación con el estado del arte** | Se comenta que el accuracy de unos 46% es razonable para 100 clases frente al 1% de un clasificador al azar, mientras que el estado del arte ronda el 75%. |
| [08:01](https://www.youtube.com/watch?v=cVtL_ITG8po&t=481s) | **Modelos preentrenados y la red ResNet** | Se presenta ImageNet, con millones de imágenes y 1.000 clases, y la red ResNet, que puede usarse tal cual o como base de una red nueva con capas adicionales. |
| [08:34](https://www.youtube.com/watch?v=cVtL_ITG8po&t=514s) | **Preparación de fotos propias para ResNet** | Se muestran seis fotos del álbum personal (un Lhasa Apso, un gato, un weaver bird, un halcón, flamencos) y se las transforma a 224x224 pixeles con tres canales para el modelo. |
| [10:42](https://www.youtube.com/watch?v=cVtL_ITG8po&t=642s) | **Carga de ResNet-50 y sus 1.000 clases** | Se carga ResNet-50, una red de 50 capas entrenada con ImageNet, y se aclara que sus 1.000 clases incluyen muchas razas de perros y especies de aves. |
| [11:47](https://www.youtube.com/watch?v=cVtL_ITG8po&t=707s) | **Predicciones top-3 y errores del modelo** | Se decodifican las top-3 predicciones de cada imagen: acierta el flamenco aunque lo llama kite, confunde la fuente con un fountain y clasifica al gato como Old English Sheepdog. |
| [12:48](https://www.youtube.com/watch?v=cVtL_ITG8po&t=768s) | **Balance del modelo preentrenado sobre fotos propias** | Se concluye que el modelo preentrenado tuvo un desempeño razonable en las imágenes propias, aunque se equivoca en algunos casos parecidos como el Lhasa Apso y el Tibetan Terrier. |

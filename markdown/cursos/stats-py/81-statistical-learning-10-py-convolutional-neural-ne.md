# Statistical Learning: 10.Py Convolutional Neural Network: CIFAR Image Data

**STATS-PY — Statistical Learning with Python** · Clase 81 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=NJ0gKDGdchQ)

## Resumen

Se introduce a las redes convolucionales (CNN) aplicadas al dataset CIFAR-100, con 100 clases, donde el azar equivale a ~1%. Se construye una CNN multi-escala en PyTorch con bloques de Conv2d, ReLU y max pool, se entrena durante 30 épocas y se llega a ~41% de accuracy en test. Al final se menciona cómo usar modelos preentrenados como ResNet.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** CNN (redes convolucionales), CIFAR-100, Conv2d, ReLU, max pooling, data loader y batch, nn.Sequential, optimizador estocástico, accuracy de validación, overfitting, ResNet preentrenada, preprocesamiento de imágenes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NJ0gKDGdchQ) | **Introducción a CNNs y el dataset CIFAR-100** | Se presenta por qué las CNNs funcionan bien con imágenes y el CIFAR-100, con 100 clases donde el azar da ~1% de accuracy. |
| [00:32](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=32s) | **Plan del lab y preprocesamiento de CIFAR** | Se describe el flujo de trabajo (datos, red, pérdida, optimizador, resultados) y se escalan los valores de 0-255 a 0-1 y se reordenan los arrays. |
| [01:03](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=63s) | **Data module con validación del 20% y batch de 128** | Se arma el módulo de datos separando 20% del entrenamiento para validación, con batches de 128 imágenes de tensores 3×32×32 en RGB. |
| [02:06](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=126s) | **Inspección visual de imágenes del batch** | Se muestran imágenes de un batch como chequeo de que el data loader funciona y se reconocen objetos como un lobo o una manzana. |
| [03:09](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=189s) | **Building block: Conv2d, ReLU y max pool** | Se define un bloque básico que aplica convolución, ReLU y max pool, para reutilizarlo con distintas escalas. |
| [03:42](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=222s) | **Lectura previa y capas personalizadas en nn** | Se recomienda leer el capítulo de CNNs antes del lab y se explica que el bloque es una capa nueva, igual que nn.Linear o nn.ReLU. |
| [04:46](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=286s) | **Arquitectura multi-escala con canales crecientes** | Se fijan los canales de entrada y salida de cada bloque, y el max pool de 2×2 reduce a la mitad el tamaño espacial en cada etapa. |
| [05:49](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=349s) | **Construcción con nn.Sequential y desempaquetado** | Se generan las capas en un bucle con list comprehension y el operador estrella, lo que es más compacto que escribirlas una por una. |
| [06:19](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=379s) | **Cabeza final: 256 a 512 y 100 clases** | Tras el último pooling queda un tensor 256×2×2, que pasa a 512 con ReLU y luego a 100 salidas, una por clase. |
| [06:50](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=410s) | **Resumen del modelo: alrededor de 1 millón de parámetros** | Se lee el summary de la red, que tiene cerca de un millón de parámetros, y se aclara que el procedimiento de entrenamiento es similar al de los labs anteriores. |
| [07:20](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=440s) | **Optimizador estocástico para clasificación** | Se elige una variante de gradiente estocástico de PyTorch pensada para problemas de clasificación, sin profundizar en sus detalles. |
| [07:52](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=472s) | **Tiempo de entrenamiento y curva de validación** | Entrenar 30 épocas tardó unos 10 minutos en una M1, y como la accuracy de validación se estanca, más épocas probablemente no ayudarían mucho. |
| [08:25](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=505s) | **Resultados: ~40% frente al 1% del azar** | Se compara el ~40% de accuracy con el 1% del azar y con el estado del arte, y se comenta que la comunidad sigue ajustando modelos y que existe riesgo de overfitting al dataset. |
| [08:59](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=539s) | **Accuracy en test y aceleración por hardware** | Se reporta cerca de 41% de accuracy en test y se mencionan aceleraciones por hardware para entrenar más rápido. |
| [09:33](https://www.youtube.com/watch?v=NJ0gKDGdchQ&t=573s) | **Modelos preentrenados: ResNet para clasificar fotos propias** | Se explica que ResNet, entrenada sobre 1000 clases, puede usarse sin entrenar desde cero, y se sugiere probar clasificación con fotos propias como en el libro. |

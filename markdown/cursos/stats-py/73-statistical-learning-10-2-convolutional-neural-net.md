# Statistical Learning: 10.2 Convolutional Neural Networks

**STATS-PY — Statistical Learning with Python** · Clase 73 de 108 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=ggOZuZnA6is)

## Resumen

La clase explica qué son las redes neuronales convolucionales (CNN) y por qué se usan para clasificar imágenes naturales. Describe las operaciones de convolución y max pooling, cómo se organizan las capas, y muestra con ResNet preentrenada cómo reutilizar modelos grandes en otras tareas, como imágenes médicas.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** CNN, convolución, filtro (kernel), feature map, max pooling, canales RGB, CIFAR-100, invariancia de ubicación, flattening, capa totalmente conectada, ImageNet, ResNet, transfer learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ggOZuZnA6is) | **Motivación de las CNN para imágenes naturales** | Se presenta la clasificación de imágenes naturales como el uso típico de las CNN, con una paleta de ejemplos del dataset. |
| [00:30](https://www.youtube.com/watch?v=ggOZuZnA6is&t=30s) | **Dataset CIFAR-100 y representación de imágenes** | Se describen las 100 clases, las imágenes de 32 por 32 píxeles, los 50.000 de entrenamiento y 10.000 de prueba, y la imagen como array 3D con canales RGB. |
| [01:34](https://www.youtube.com/watch?v=ggOZuZnA6is&t=94s) | **Intuición jerárquica de rasgos locales a formas complejas** | Se explica cómo la red detecta primero bordes y manchas pequeñas y luego las combina en partes y objetos completos, usando convolución y pooling. |
| [02:35](https://www.youtube.com/watch?v=ggOZuZnA6is&t=155s) | **Operación de convolución con filtro deslizante** | Se muestra con una matriz de 2 por 2 cómo el filtro se desliza sobre la imagen haciendo productos punto que resaltan donde aparece un patrón similar. |
| [05:15](https://www.youtube.com/watch?v=ggOZuZnA6is&t=315s) | **Filtros aprendidos y feature maps en color** | Los filtros se aprenden durante el entrenamiento; con ejemplos de rayas verticales y horizontales se ve cómo cada filtro produce un feature map y cómo se suman los canales RGB. |
| [06:53](https://www.youtube.com/watch?v=ggOZuZnA6is&t=413s) | **Max pooling y reducción de dimensión** | Se explica el max pooling en bloques de 2 por 2 que toma el máximo de cada bloque, lo que afina la detección y reduce la dimensión en un factor de 4. |
| [07:55](https://www.youtube.com/watch?v=ggOZuZnA6is&t=475s) | **Arquitectura de la CNN: canales y filtros** | Se muestra cómo cada filtro genera un canal nuevo, cómo el pooling achica la imagen mientras aumenta la cantidad de filtros y cómo cada filtro necesita tantos canales como la capa anterior. |
| [10:37](https://www.youtube.com/watch?v=ggOZuZnA6is&t=637s) | **De features finas a gruesas y aplanado final** | Se discute cómo las features se vuelven más gruesas y menos locales al subir de capa, y cómo al final se aplana la salida hacia una capa totalmente conectada con las clases. |
| [11:42](https://www.youtube.com/watch?v=ggOZuZnA6is&t=702s) | **Profundidad de redes y ResNet de 50 capas** | Se menciona una red entrenada con ImageNet de 1.000 clases y 50 capas, que se usará más adelante en una demostración. |
| [12:12](https://www.youtube.com/watch?v=ggOZuZnA6is&t=732s) | **Parámetros de la CNN: pesos de los filtros** | Se explica que los parámetros son los pesos de los filtros y que su cantidad crece con los canales, por lo que se aprenden durante el entrenamiento. |
| [12:43](https://www.youtube.com/watch?v=ggOZuZnA6is&t=763s) | **Redes preentrenadas y bases de imágenes masivas** | Se describen bases como ImageNet y el entrenamiento distribuido en empresas como Google y Facebook, que luego publican redes preentrenadas. |
| [13:19](https://www.youtube.com/watch?v=ggOZuZnA6is&t=799s) | **Demo: ResNet clasifica fotos de un álbum** | Se muestran las predicciones top 3 de una ResNet preentrenada sobre fotos reales, con aciertos como el flamenco y errores como el gato confundido con un perro pastor. |
| [15:24](https://www.youtube.com/watch?v=ggOZuZnA6is&t=924s) | **Pregunta sobre qué pesos son preentrenados** | Un participante pregunta si en la demo hubo entrenamiento, y se aclara que la red se usó tal cual, sin entrenar nada nuevo. |
| [15:55](https://www.youtube.com/watch?v=ggOZuZnA6is&t=955s) | **Reutilizar capas preentrenadas para imágenes médicas** | Se explica que las primeras capas aprenden rasgos generales y pueden reutilizarse con pocos datos propios, como en mamografías donde el preentrenamiento usa unas 100.000 imágenes. |

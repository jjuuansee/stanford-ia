# PyTorch Tutorial,  Drew Kaul

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 22 de 23 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=Uv0AIRr3ptg)

## Resumen

Clase introductoria de PyTorch para la materia de NLP: explica tensores, sus operaciones y shapes, y cómo funciona autograd para calcular gradientes. Termina armando redes con nn.Module y mostrando el training loop con optimizador y función de pérdida.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** tensores, dtype, broadcasting, matmul batched, reshape y view, shape como herramienta de debugging, requires_grad, autograd y backward(), acumulación de gradientes y zero_grad, nn.Linear, nn.Sequential, nn.Module (MLP), Adam, cross entropy loss

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Uv0AIRr3ptg) | **Objetivos de la clase y setup en Colab** | Se presentan los temas del día (tensores, autograd, optimización y training loop) y se indica copiar el notebook de Colab desde el sitio del curso. |
| [01:08](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=68s) | **Qué es PyTorch y comparación con TensorFlow** | Se explica que PyTorch sirve para manipular tensores en GPU y para armar redes neuronales con building blocks, y que es uno de los dos frameworks principales junto con TensorFlow. |
| [02:09](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=129s) | **Tensores como arrays multidimensionales** | Los tensores se presentan como el equivalente de los arrays de NumPy, con ejemplos de imágenes y batches representados como tensores de 2, 3 y 4 dimensiones. |
| [03:13](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=193s) | **Creación de tensores y tipos de dato (dtype)** | Se crean tensores desde listas con torch.tensor y se muestra cómo PyTorch infiere o especifica el dtype, como float32. |
| [05:20](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=320s) | **Constructores, rangos y operaciones elemento a elemento** | Se ven torch.zeros, torch.ones y torch.arange, las operaciones aritméticas aplicadas elemento a elemento, y el padding como alternativa a los tensores de forma irregular. |
| [08:29](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=509s) | **Multiplicación de matrices y broadcasting** | Se explican matmul, el operador @ y la multiplicación batched, junto con las reglas de compatibilidad de dimensiones para broadcasting. |
| [11:08](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=668s) | **Shapes, debugging, reshape y view** | Se insiste en imprimir los shapes como principal herramienta de debugging y se muestran reshape y transpose para reorganizar datos en batches. |
| [14:22](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=862s) | **GPUs, conversión con NumPy y vectorización** | Se destaca que los tensores aprovechan la GPU, se convierten desde y hacia NumPy, y permiten operaciones vectorizadas sobre batches de datos. |
| [15:24](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=924s) | **Reducciones: sum y mean por dimensión** | Se explica que la dimensión indicada en sum o mean es la que se colapsa, con ejemplos de promedio por filas y por columnas. |
| [20:38](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1238s) | **Indexado, slicing y conversión a escalar con .item()** | Se repasan indexado, slicing y list indexing al estilo NumPy, y cómo extraer un escalar de Python con .item() para usar la loss. |
| [27:07](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1627s) | **Autograd: requires_grad, backward y acumulación de gradientes** | Se muestra cómo PyTorch calcula gradientes con backward(), por qué se acumulan entre llamadas y por qué hay que resetearlos con zero_grad. |
| [34:26](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2066s) | **nn.Linear y forma de las entradas** | Se explica nn.Linear como una transformación ax+b sobre la última dimensión, con ejemplos de shapes, errores típicos y los parámetros weight y bias. |
| [40:24](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2424s) | **Otras capas, activaciones y nn.Sequential** | Se mencionan convoluciones, batch norm y pooling, se aplica sigmoid como no linealidad y se componen capas con nn.Sequential. |
| [42:02](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2522s) | **Definir un MLP con nn.Module** | Se arma un multi-layer perceptron heredando de nn.Module, definiendo las capas en __init__ y el pase hacia adelante en forward. |
| [44:05](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2645s) | **Optimizador Adam, cross entropy y training loop** | Se instancian Adam y la pérdida cross entropy, y se recorre el ciclo de entrenamiento: zero_grad, forward, cálculo de loss, backward y step. |
| [46:11](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2771s) | **Cierre: de los fundamentos a los frameworks** | Se resume que entender backprop y gradientes sirve de base para usar PyTorch en los próximos assignments sin implementar todo a mano. |

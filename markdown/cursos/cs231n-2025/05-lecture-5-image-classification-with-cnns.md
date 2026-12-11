# Lecture 5: Image Classification with CNNs

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 5 de 18 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=f3g1zGdxptI)

## Resumen

Clase de Stanford CS231N que cierra el bloque de fundamentos de deep learning y arranca la parte de visión por computadora. Explica por qué se pasó de feature representations hechas a mano a redes entrenadas end-to-end, y desarrolla las capas convolucionales y de pooling: filtros, padding, stride, receptive fields, cálculo de tamaños y parámetros, y translation equivariance.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Convolution layer, Filtros / kernels, Padding y stride, Receptive field, Max pooling, Feature representations, End-to-end learning, Backpropagation, Activation maps, Translation equivariance, Transformers vs CNNs, Cantidad de parámetros y FLOPs

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=f3g1zGdxptI) | **Presentación del instructor** | Justin se presenta: su doctorado en Stanford, la creación de CS231N, su paso por Facebook AI Research, Michigan y World Labs. |
| [01:09](https://www.youtube.com/watch?v=f3g1zGdxptI&t=69s) | **Recap: clasificadores lineales, loss y optimización** | Se repasa el pipeline de deep learning: clasificación lineal, softmax y SVM loss, y optimizadores como SGD, RMSProp y Adam (premiado en ICLR 2025). |
| [05:22](https://www.youtube.com/watch?v=f3g1zGdxptI&t=322s) | **Recap: redes neuronales y backpropagation** | Se muestran las limitaciones de los linear classifiers, el paso a redes con dos capas y no linealidad, los computational graphs y el backpropagation local. |
| [11:07](https://www.youtube.com/watch?v=f3g1zGdxptI&t=667s) | **La receta general y el giro hacia visión** | Se resume la receta universal del deep learning y se presenta el segundo bloque del curso, con la convolution y el pooling como nuevos nodos del grafo. |
| [13:43](https://www.youtube.com/watch?v=f3g1zGdxptI&t=823s) | **Feature representations hechas a mano** | Se explican color histograms y histogram of oriented gradients, usados antes de las redes neuronales como entrada a un clasificador. |
| [18:57](https://www.youtube.com/watch?v=f3g1zGdxptI&t=1137s) | **Features diseñadas vs aprendizaje end-to-end** | Se compara el esquema de feature extractor más clasificador con las redes end-to-end, donde gradient descent y los datos aprenden todo el sistema. |
| [22:05](https://www.youtube.com/watch?v=f3g1zGdxptI&t=1325s) | **Estructura espacial y arquitectura de ConvNets** | Se explica que aplanar la imagen destruye la estructura 2D y se presenta la estructura típica de una ConvNet: capas de convolución y pooling más capas fully connected. |
| [24:09](https://www.youtube.com/watch?v=f3g1zGdxptI&t=1449s) | **Historia: de LeNet y AlexNet a los Transformers** | Se recorre la historia desde LeNet (1998) y AlexNet (2012), las tareas dominadas por CNNs y su reemplazo parcial por transformers desde 2020. |
| [30:23](https://www.youtube.com/watch?v=f3g1zGdxptI&t=1823s) | **De fully connected a convolution layer** | Se reinterpreta la capa fully connected como template matching y se introducen filtros pequeños que se deslizan por la imagen y generan activation maps. |
| [36:38](https://www.youtube.com/watch?v=f3g1zGdxptI&t=2198s) | **Preguntas: filtros, bias e hiperparámetros** | Se aclara cómo se aprenden los filtros por gradient descent, qué es un parámetro frente a un hiperparámetro y cómo se usa el bias. |
| [41:19](https://www.youtube.com/watch?v=f3g1zGdxptI&t=2479s) | **Convolución en batch y stacking con no linealidades** | Se formula la capa de convolución con tensores 4D y se explica que apilar convoluciones sin activación equivale a una sola capa lineal. |
| [45:26](https://www.youtube.com/watch?v=f3g1zGdxptI&t=2726s) | **Qué aprenden los filtros** | Se visualizan los filtros de la primera capa de AlexNet (colores y bordes) y los patrones más complejos de capas profundas, con la inicialización aleatoria que rompe la simetría. |
| [49:33](https://www.youtube.com/watch?v=f3g1zGdxptI&t=2973s) | **Tamaño espacial: padding y stride** | Se deducen las fórmulas del tamaño de salida, cómo el padding mantiene el tamaño y cómo el stride reduce la resolución. |
| [52:10](https://www.youtube.com/watch?v=f3g1zGdxptI&t=3130s) | **Receptive fields** | Se explica cómo el receptive field crece linealmente con capas apiladas y exponencialmente al usar strided convolutions. |
| [55:46](https://www.youtube.com/watch?v=f3g1zGdxptI&t=3346s) | **Ejemplo: parámetros y FLOPs de una conv** | Se calculan tamaño de salida, parámetros (760) y operaciones multiply-add (~768.000) para una convolución concreta, y se mencionan variantes 1D y 3D. |
| [59:24](https://www.youtube.com/watch?v=f3g1zGdxptI&t=3564s) | **Pooling layers** | Se presenta el pooling como downsampling barato, con max pooling y average pooling, y se responden dudas sobre padding, tamaños de imagen y no linealidad. |
| [1:04:37](https://www.youtube.com/watch?v=f3g1zGdxptI&t=3877s) | **Translation equivariance y cierre** | Se muestra que convolution y pooling conmutan con la traslación, lo que incorpora el prior de que el contenido no depende de su posición absoluta, y se adelanta la próxima clase. |

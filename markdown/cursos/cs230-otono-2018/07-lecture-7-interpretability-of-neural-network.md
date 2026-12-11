# Lecture 7 - Interpretability of Neural Network

**CS230 — Deep Learning (Otoño 2018)** · Clase 7 de 10 · 1 h 34 min · [Ver en YouTube](https://www.youtube.com/watch?v=gCJCgQW_LKc)

## Resumen

La clase presenta métodos para interpretar qué ven las redes convolucionales, tanto para explicar una predicción concreta (saliency maps, occlusion sensitivity, class activation maps) como para entender las representaciones internas de las capas (gradient ascent, dataset search, deconvolución). Cierra con una explicación intuitiva de la deconvolución, la reconstrucción por capas de Zeiler y Fergus, y Deep Dream.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** saliency maps, occlusion sensitivity, class activation maps, global average pooling, gradient ascent, class model visualization, dataset search, receptive field, deconvolución (transposed convolution), sub-pixel convolution, unpooling con switches, ReLU backward / DeconvNet, Deep Dream

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gCJCgQW_LKc) | **Introducción y plan de la clase** | Se recuerda el módulo de CNNs y se plantea la necesidad de interpretar redes en lugar de depender solo de prueba y error. |
| [02:42](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=162s) | **Caso pet shop y saliency maps** | Se presenta el caso del clasificador de animales y se explica cómo usar el gradiente del score pre-softmax respecto de la entrada para ver qué píxeles importan. |
| [07:25](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=445s) | **Occlusion sensitivity con parche gris** | Se tapa la imagen con un cuadrado gris desplazado en una grilla para armar un mapa de confianza de la clase y ubicar el objeto. |
| [13:17](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=797s) | **Class activation maps y global average pooling** | Se reemplaza flatten y fully connected por global average pooling para obtener un mapa de activación por clase que localiza el objeto. |
| [21:53](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=1313s) | **Por qué GAP no pierde información espacial** | Se demuestra con la fórmula de la suma sobre posiciones que los pesos de cada feature map permiten mapear el score a cada ubicación de la imagen. |
| [26:09](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=1569s) | **Visualizaciones para datos no imagen y atención** | Se responde qué visualizar en audio o texto y se adelanta que los modelos de atención muestran qué partes de una oración importan. |
| [28:47](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=1727s) | **Gradient ascent: qué representa una clase para la red** | Se maximiza el score de una clase con regularización (L2, blur, clipping) para visualizar el prototipo que la red aprendió, y se generaliza a cualquier activación. |
| [33:32](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=2012s) | **Dataset search y receptive field** | Se buscan las imágenes del dataset que más activan un feature map y se explica que cada activación solo ve un subparche del input, creciendo con la profundidad. |
| [39:27](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=2367s) | **Motivación de la deconvolución en visualización** | Se presentan usos de la deconvolución en generadores de GANs, segmentación y reconstrucción, y se plantea reconstruir una activación con un solo pase hacia atrás. |
| [43:48](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=2628s) | **Convolución 1D como multiplicación matriz-vector** | Se escribe la convolución con padding y stride como una matriz W y se asume W ortogonal para que la inversa sea su transpuesta. |
| [1:05:00](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=3900s) | **Sub-pixel convolution, upsampling y supuesto de ortogonalidad** | Se muestra que la deconvolución equivale a convolución con pesos invertidos, ceros intercalados y stride dividido por dos, y se discute cuándo usar pesos existentes o reentrenar. |
| [1:13:36](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=4416s) | **Unpooling con switches y ReLU inversa** | Se explica que max pooling no es invertible y que los switches guardan la ubicación del máximo, y se define la ReLU backward y la variante DeconvNet. |
| [1:20:30](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=4830s) | **Visualización por capas: Zeiler & Fergus y DeepViz** | Se muestran los patrones que activan filtros de cada capa, desde bordes hasta caras, texto y arrugas, y la herramienta DeepViz. |
| [1:28:46](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=5326s) | **Deep Dream y alucinaciones de la red** | Se explica Deep Dream como gradient ascent que amplifica activaciones, y se muestra que la red reconstruye manos con mancuernas porque no vio mancuernas aisladas. |
| [1:33:36](https://www.youtube.com/watch?v=gCJCgQW_LKc&t=5616s) | **Resumen y usos de las visualizaciones** | Se repasan qué método responde cada pregunta y se mencionan usos como segmentación, GANs y detección de neuronas muertas. |

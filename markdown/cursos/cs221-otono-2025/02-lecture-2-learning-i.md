# Lecture 2: Learning I

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 2 de 20 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=ypZJaTqrNdk)

## Resumen

Clase de CS221 que primero repasa einops/einsum como notación unificada para operar con tensors, y luego presenta backpropagation construyendo un mini PyTorch con computation graphs. En la segunda mitad introduce el aprendizaje supervisado con linear regression: hypothesis class, loss function y optimización con gradient descent.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** tensors y órdenes, einops, einsum, gradiente y derivadas parciales, computation graph, backpropagation, regla de la cadena, hypothesis class, loss function, squared loss, gradient descent, learning rate

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ypZJaTqrNdk) | **Repaso de tensors y nombres de ejes** | Se recuerda que los tensors son los átomos del ML, se define el orden de un tensor y se explica cómo nombrar los ejes con einops. |
| [02:41](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=161s) | **Einsum con vectores** | Ejemplos de einsum con vectores: identidad, suma, producto elemento a elemento, dot product y outer product, mostrando cómo la notación enruta los ejes. |
| [11:14](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=674s) | **Einsum con matrices y regla general** | Sumas por filas y columnas, transpuesta, producto matriz-vector y matriz-matriz, y la regla general de recorrer los ejes de entrada, multiplicar y acumular en la salida. |
| [17:11](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=1031s) | **Objetivos y gradientes: motivación con regresión** | Se introduce la idea de funciones objetivo sobre tensors y se arma un ejemplo de loss con X, w e y para motivar el uso de gradientes. |
| [22:27](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=1347s) | **Gradientes y derivadas parciales** | Repaso de cálculo en 1D y 2D y con NumPy: el gradiente indica la dirección de mayor aumento y tiene la misma forma que la entrada. |
| [32:39](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=1959s) | **Computation graphs y autodiff** | Se motiva la diferenciación automática en modo reverso y se construye un mini PyTorch con nodos de input, suma y cuadrado, evaluando el forward. |
| [41:50](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=2510s) | **Backward pass y regla de la cadena** | Se calculan los gradientes nodo por nodo desde la raíz, empujando el crédito a las dependencias con la regla de la cadena. |
| [50:30](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=3030s) | **Algoritmo de backpropagation completo** | Se recorre el algoritmo general con orden topológico, forward y backward, y se resume cómo esto es esencialmente lo que hace PyTorch. |
| [56:14](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=3374s) | **Aprendizaje supervisado: predictores y datos** | Se define la tarea de predecir con un predictor, los training examples y las tres preguntas que debe resolver un learning algorithm. |
| [59:00](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=3540s) | **Hypothesis class en linear regression** | Se define el conjunto de predictores lineales mediante parámetros (weight y bias) y la relación con el concepto de model architecture. |
| [1:02:35](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=3755s) | **Loss function y training loss** | Se define el residual y el squared loss por ejemplo, se promedia en el training loss y se comparan dos predictores. |
| [1:06:15](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=3975s) | **Optimización con gradient descent** | Se calcula el gradiente del training loss, se actualizan los parámetros con el learning rate y se itera, con notas sobre divergencia, convexidad y otros optimizadores. |
| [1:11:38](https://www.youtube.com/watch?v=ypZJaTqrNdk&t=4298s) | **Resumen del flujo de aprendizaje** | Recapitulación del esquema hypothesis class, loss function y algoritmo de optimización como plantilla general de ML. |

# Lecture 11 - Deep Learning - II

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 11 de 23 · 1 h 51 min · [Ver en YouTube](https://www.youtube.com/watch?v=4wmqDaFhs9E)

## Resumen

La clase retoma backpropagation como aplicación de la regla de la cadena multivariada, usando Jacobianos y un grafo de computación para calcular los gradientes de todos los pesos de una red. Después discute mini-batch gradient descent, la expresividad de las redes (teorema de aproximación universal, vínculo con kernels y procesos gaussianos) y por qué el deep learning ganó terreno frente a los SVMs. Cierra con una introducción informal al tradeoff bias-variance.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** backpropagation, regla de la cadena multivariada, Jacobiano, grafo de computación, gradient descent, mini-batch gradient descent, broadcasting, ReLU y vanishing gradient, teorema de aproximación universal, kernel implícito de una red, regresión logística como GLM, bias-variance tradeoff

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4wmqDaFhs9E) | **Plan de la clase y repaso de redes neuronales** | Se anuncia que se cerrará deep learning con backpropagation y se introduce regularización, y se recuerda que una red es una composición de capas de neuronas. |
| [03:50](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=230s) | **Backpropagation como regla de la cadena y Jacobianos** | Se explica que backpropagation es solo la regla de la cadena y se define el Jacobiano como la derivada de una función vectorial respecto de su entrada. |
| [05:07](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=307s) | **Gradient descent frente a resolver el gradiente igual a cero** | Se responde por qué no resolver analíticamente el gradiente igual a cero: solo es posible en algunos modelos y en funciones no convexas el punto estacionario puede ser un mínimo local o un máximo. |
| [08:23](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=503s) | **Grafo de computación de la red binaria y pérdida** | La red se representa como una secuencia de bloques (z = Wa + b, activación no lineal) hasta la salida escalar, con la pérdida de entropía cruzada binaria. |
| [11:30](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=690s) | **Gradiente con la regla de la cadena multivariada** | Se descompone la derivada de la pérdida respecto de un peso en productos de derivadas locales, identificando las dimensiones de cada Jacobiano (escalar, vector o fila). |
| [17:30](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=1050s) | **Jacobianos intermedios y cálculo por elementos** | Se justifica calcular las derivadas elemento a elemento por eficiencia computacional, evitando tensores tridimensionales casi todos en cero. |
| [24:27](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=1467s) | **Reutilización de cómputos y el daisy chain de Jacobianos** | Se muestra que la cadena de Jacobianos se colapsa en un escalar y que los cálculos previos se reutilizan al derivar respecto de pesos de capas anteriores. |
| [38:31](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=2311s) | **La parte final de la red es una regresión logística** | Se muestra que todo lo que está a la derecha de la última capa oculta equivale a una GLM (regresión logística en clasificación binaria), con gradiente y - ŷ multiplicado por la entrada. |
| [45:40](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=2740s) | **Jacobianos de activaciones y de capas lineales** | La activación elemento a elemento produce una matriz diagonal con g', mientras que la transformación lineal z = Wa + b produce simplemente la matriz W. |
| [52:19](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=3139s) | **Gradiente respecto de w_ij y producto externo** | Se demuestra que el gradiente de la pérdida respecto de W es el producto externo entre el vector de gradientes en z y la activación de la capa anterior. |
| [1:04:21](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=3861s) | **Actualización de pesos y orden de cálculo en backprop** | Se aplica el paso de gradient descent a cada capa y se explica que el cálculo se hace de la última capa hacia atrás para reutilizar resultados intermedios. |
| [1:08:48](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=4128s) | **Resumen de backpropagation y dudas sobre matrices** | Se recapitulan los bloques repetidos (a a z y z a) y se aclaran dudas sobre la forma de los productos externos y las transpuestas. |
| [1:13:06](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=4386s) | **Mini-batch gradient descent y broadcasting** | Se define la función de costo sobre un mini-batch de tamaño B y se explica cómo sumar un bias m×1 a una matriz m×B mediante broadcasting. |
| [1:20:36](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=4836s) | **SGD, condiciones de convergencia y tamaño de batch** | Se discuten las condiciones de Robbins-Monro sobre el learning rate para convergir a un óptimo local y por qué en la práctica se usa mini-batch en GPUs con menos ruido. |
| [1:26:38](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=5198s) | **Redes como aprendizaje de representaciones** | Se interpreta la red como un feature map aprendido (phi(x)) seguido de un modelo lineal, entrenados conjuntamente. |
| [1:29:47](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=5387s) | **Kernel implícito y vínculo con procesos gaussianos** | Cada red define un kernel phi(x_i)ᵀphi(x_j), y una capa oculta con infinitas neuronas converge a un proceso gaussiano. |
| [1:32:32](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=5552s) | **Teorema de aproximación universal** | Se enuncia que una red con una capa oculta puede aproximar cualquier función continua en una región acotada con precisión arbitraria, aclarando que es un resultado de existencia. |
| [1:40:06](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=6006s) | **Clase de hipótesis y transición a bias-variance** | Se señala que la expresividad de las redes es muy grande y se anticipa que el próximo tema será el tradeoff bias-variance. |
| [1:41:11](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=6071s) | **Redes neuronales frente a SVMs y kernels** | Se comparan los motivos del auge de las redes: no hay que diseñar kernels a mano, las redes aprenden features y hoy hay más datos y GPUs. |
| [1:45:24](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=6324s) | **Kernels, SVMs y redes como extractores de features** | Se menciona que las SVMs siguen usándose con pocos datos y que una red entrenada puede usarse como extractor de features para otros algoritmos. |
| [1:47:01](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=6421s) | **ReLU y el problema del vanishing gradient** | Se explica que ReLU mitiga el vanishing gradient de las activaciones saturadas, aunque con gradiente nulo para valores negativos, y se mencionan variantes como leaky ReLU. |
| [1:48:34](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=6514s) | **Preguntas sobre expresividad y el teorema de aproximación** | Se aclara que el teorema no dice cómo encontrar los pesos ni cuántas muestras se necesitan, y que la idea clave es la gran expresividad de las redes. |
| [1:50:39](https://www.youtube.com/watch?v=4wmqDaFhs9E&t=6639s) | **Cierre: backprop como cadena de Jacobianos** | Se resume que backpropagation es una cadena de Jacobianos simples (diagonales y matrices W) con una parte final tipo regresión logística, y se invita a revisar las notas. |

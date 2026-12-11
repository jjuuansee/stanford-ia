# Stanford CS109 I Deep Learning I 2022 I Lecture 25

**Videos sueltos de IA** · Clase 39 de 98 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=MSfI6TTgyl4)

## Resumen

La clase de CS109 (Stanford, 2022) introduce el deep learning a partir de la regresión logística: se repasan la clasificación, la función de verosimilitud y el gradient ascent. Después se explica cómo apilar regresiones logísticas para formar una red neuronal y cómo la regla de la cadena permite calcular las derivadas de todos sus parámetros.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Regresión logística, Función sigmoide, Log-likelihood de Bernoulli, Maximum likelihood estimation (MLE), Gradient ascent, Tamaño del paso e hiperparámetros, Capas ocultas, Regla de la cadena, Backpropagation, Inicialización aleatoria de parámetros, Softmax y clasificación multiclase, Convoluciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=5s) | **Bienvenida y panorama general del deep learning** | Se presenta la clase de hoy como una visión general, con foco en la curiosidad más que en memorizar cada detalle. |
| [01:07](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=67s) | **Aplicaciones: Go, arte generativo y diagnóstico de cáncer** | Se muestran ejemplos impactantes de deep learning como AlphaGo, la generación de arte con Stable Diffusion y la detección de cáncer de piel. |
| [03:41](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=221s) | **Repaso de clasificación, parámetros y conjunto de test** | Se recuerda que un clasificador aprende parámetros a partir de datos de entrenamiento y se evalúa con un conjunto de test separado. |
| [05:46](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=346s) | **Regresión logística: modelo, sigmoide y analogía del sombrero** | Se explica la regresión logística como suma ponderada de entradas comprimida por una sigmoide, con la analogía del Sombrero Seleccionador de Harry Potter. |
| [08:22](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=502s) | **Log-likelihood de Bernoulli y gradient ascent** | Se muestra que la log-likelihood de Bernoulli evalúa qué tan buenos son los parámetros, y que el gradient ascent los mejora siguiendo sus derivadas. |
| [10:27](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=627s) | **Discusión: regresión logística frente a naive Bayes** | Se responden preguntas sobre cuándo elegir naive Bayes o regresión logística, y sobre las diferencias de enfoque entre ambos. |
| [15:13](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=913s) | **Derivadas parciales, convexidad y tamaño del paso** | Se aclara por qué hacen falta todas las derivadas parciales, por qué no conviene igualar a cero, y cómo el tamaño del paso afecta la convergencia. |
| [21:57](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=1317s) | **De la neurona biológica a apilar regresiones logísticas** | Se presenta la analogía con la neurona humana y la idea simple de conectar muchas regresiones logísticas como bloques de Lego. |
| [24:32](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=1472s) | **Por qué una sola regresión no alcanza para visión** | Con el ejemplo del dígito cero se muestra que una regresión logística es demasiado simple para reconocer imágenes, por la alta dimensión y la interacción compleja de los píxeles. |
| [29:43](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=1783s) | **Capa oculta y red neuronal de dos niveles** | Se introduce la capa oculta, donde cada neurona es una regresión logística sobre las entradas, y una regresión final que combina sus salidas. |
| [32:17](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=1937s) | **Demo en vivo: red que reconoce dígitos a mano** | Se muestra una red entrenada que recibe los píxeles de un dígito dibujado y activa la neurona de salida correspondiente, con sus capas explicadas. |
| [35:23](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=2123s) | **Inicialización aleatoria, capas y diseño de arquitectura** | Se explica que los pesos se inicializan al azar para que las neuronas aprendan cosas distintas, y que la profundidad y el número de neuronas son decisiones de diseño tipo hiperparámetros. |
| [39:33](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=2373s) | **Objetivos de la clase y mitos del deep learning** | Se fijan los objetivos: entender la regla de la cadena, desmitificar el deep learning y preparar el trabajo práctico. |
| [41:07](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=2467s) | **Notación de la red y pase hacia adelante** | Se definen X, la capa oculta H, la salida Yhat y los parámetros de cada capa, y se describe cómo se calcula la predicción con el forward pass. |
| [48:55](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=2935s) | **Evaluación de la red con MLE y distribución de Bernoulli** | Se justifica usar la likelihood de Bernoulli sobre la salida de la red como función de evaluación diferenciable, con su versión logarítmica. |
| [54:42](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=3282s) | **Conteo de parámetros de la red** | Se hace un ejercicio para contar los parámetros entre la entrada y la capa oculta (820 con sesgos) y entre la capa oculta y la salida. |
| [59:43](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=3583s) | **Log-likelihood de la red y necesidad de derivadas** | Se plantea que para entrenar hay que maximizar la log-likelihood, lo que exige calcular la derivada respecto de cada parámetro. |
| [1:02:19](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=3739s) | **Regla de la cadena y derivada de la capa de salida** | Se descompone la log-likelihood en pasos intermedios y se aplica la regla de la cadena para derivar respecto de los pesos de la capa de salida. |
| [1:09:34](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=4174s) | **Backpropagation hacia la capa oculta y cierre del cálculo** | Se propagan las derivadas hacia atrás hasta los pesos de la capa oculta y se concluye que la regla de la cadena permite entrenar redes de cualquier tamaño. |
| [1:13:11](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=4391s) | **Redes como aproximadoras de funciones y demo de playground** | Se muestra una demo donde las redes aprenden círculos y espirales, y se comenta la idea de que pueden aproximar casi cualquier función. |
| [1:14:46](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=4486s) | **Extensiones: softmax, multiclase y convoluciones** | Se mencionan la sigmoide reemplazada por softmax para problemas multiclase y las capas con pesos compartidos llamadas convoluciones. |
| [1:15:48](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=4548s) | **Qué aprenden las capas: caras, corteza visual y escalado** | Se describe que las primeras capas detectan bordes y las intermedias partes de caras, como en la corteza visual V1, y se comenta el escalado a redes gigantes para ImageNet. |
| [1:19:24](https://www.youtube.com/watch?v=MSfI6TTgyl4&t=4764s) | **Criatura entrenada con refuerzo y cierre de la clase** | Se muestra la criatura que aprendió a comer puntos rojos y evitar los verdes, con una red que predice acciones, y se cierra anticipando la clase del viernes sobre ética. |

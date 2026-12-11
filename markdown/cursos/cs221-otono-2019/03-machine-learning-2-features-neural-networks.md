# Machine Learning 2 - Features, Neural Networks

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 3 de 19 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=BRgKyNdD9qU)

## Resumen

La clase repasa el aprendizaje como problema de minimización de la training loss y cómo el diseño de features determina qué predictores son posibles, incluso con modelos lineales. Después introduce las redes neuronales como forma de aprender features automáticamente, explica backpropagation con grafos de computación y cierra con nearest neighbors como modelo no paramétrico.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** training loss, residual y margin, stochastic gradient descent, feature templates, hypothesis class, expresividad de un modelo lineal, sigmoide y gradiente cero, red neuronal con capa oculta, grafo de computación, regla de la cadena, backpropagation, nearest neighbors

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=5s) | **Anuncios sobre tareas y sección del jueves** | Se avisa el vencimiento de la tarea 1, se presenta la tarea 2 de sentiment y se anuncia una sección sobre backpropagation, nearest neighbors y scikit-learn. |
| [01:36](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=96s) | **Repaso: aprendizaje como optimización de la pérdida** | Se recuerda que aprender es elegir un predictor minimizando la training loss, que es el promedio de las pérdidas individuales sobre el conjunto de entrenamiento. |
| [03:13](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=193s) | **Pérdidas para regresión y clasificación binaria** | Se explican el residual en regresión (pérdida cuadrática o absoluta) y el margin en clasificación (pérdida hinge o logística), junto con la discusión de cuándo usar cada una. |
| [06:51](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=411s) | **Ejemplo de regresión lineal con tres puntos** | Se visualiza la training loss de un caso de tres ejemplos en dos dimensiones y cómo cada punto impone una preferencia sobre los pesos w1 y w2. |
| [14:22](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=862s) | **Gradient descent frente a stochastic gradient descent** | Se compara el descenso por gradiente completo con SGD, que da un paso por ejemplo y escala mejor a datasets grandes o datos en línea. |
| [16:26](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=986s) | **¿Clasificadores lineales pueden dar fronteras circulares?** | Se plantea la pregunta de si un clasificador lineal puede separar regiones circulares usando features no lineales, y se anticipa que la respuesta depende de qué se entiende por lineal. |
| [18:01](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=1081s) | **Feature templates y representación sparse** | Se define el feature template como un grupo de features calculadas de la misma forma y se muestra cómo representar vectores dispersos con diccionarios en lugar de arreglos. |
| [25:00](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=1500s) | **Hypothesis class y expresividad de los features** | Se define la hypothesis class como el conjunto de predictores alcanzables con un feature map y se compara la expresividad de features lineales frente a cuadráticos. |
| [35:11](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=2111s) | **Linealidad en w frente a no linealidad en x** | Se aclara que el score es lineal en los pesos, lo que hace convexa la pérdida, aunque el predictor sea no lineal en la entrada, y se muestra cómo elevar la dimensión vuelve lineal un problema circular. |
| [39:34](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=2374s) | **Ejercicio de diseño de features para respuestas en chat** | Se diseñan features para predecir si un mensaje responde a otro, discutiendo el tiempo transcurrido, su discretización, palabras compartidas y el riesgo de sparsity. |
| [50:41](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=3041s) | **Motivación de redes: descomponer el problema en subproblemas** | Se usa el ejemplo de dos autos que pueden colisionar para mostrar cómo un problema complejo se separa en subproblemas lineales combinados por una no linealidad. |
| [57:37](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=3457s) | **Sigmoide, capa oculta y elección de activaciones** | Se explica que la función escalón tiene gradiente cero y se reemplaza por la sigmoide, se describe la red con capa oculta aprendiendo sus features y se discuten la simetría de inicialización y la preferencia actual por ReLU. |
| [1:05:07](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=3907s) | **Entrenamiento de redes y grafos de computación** | Se plantea la pérdida de la red como función de V y w y se introduce el grafo de computación como forma de visualizar y calcular gradientes, base de frameworks como PyTorch y TensorFlow. |
| [1:13:36](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=4416s) | **Regla de la cadena y backpropagation con forward y backward** | Se calcula el gradiente de la hinge loss sobre un grafo multiplicando derivadas parciales por las aristas y se presenta el algoritmo de backpropagation con pasadas forward y backward. |
| [1:18:22](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=4702s) | **Convexidad frente a optimización no convexa** | Se explica que la pérdida lineal es convexa y SGD llega al mínimo global, mientras que en redes neuronales la pérdida no es convexa y puede haber óptimos locales. |
| [1:19:23](https://www.youtube.com/watch?v=BRgKyNdD9qU&t=4763s) | **Nearest neighbors y compromisos entre modelos** | Se describe nearest neighbors como modelo no paramétrico que guarda los ejemplos y predice con el vecino más cercano, y se cierra comparando velocidad, facilidad de aprendizaje y poder expresivo de los tres enfoques. |

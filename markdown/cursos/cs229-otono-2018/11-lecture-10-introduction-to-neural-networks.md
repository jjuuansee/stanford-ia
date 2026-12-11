# Lecture 10 - Introduction to Neural Networks

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 11 de 21 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=MfIjxPh6Pys)

## Resumen

La clase presenta la regresión logística como caso particular de una red neuronal, usando como ejemplo la detección de gatos en imágenes. A partir de ahí extiende el modelo a varias clases (sigmoide por salida y softmax), introduce capas ocultas y forward propagation con notación matricial, y cierra con la función de costo y la idea de backpropagation.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Regresión logística, Función sigmoide, Pérdida logística (binary cross-entropy), Gradient descent, Neurona: parte lineal más activación, Softmax, Softmax cross-entropy, Capas ocultas y fully connected, Forward propagation, Vectorización y broadcasting, Función de costo y batch gradient descent, Backpropagation y regla de la cadena

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MfIjxPh6Pys) | **Bienvenida y plan de la clase** | Se presenta la clase sobre deep learning y se anuncia que se partirá de regresión logística para llegar a las redes neuronales. |
| [01:09](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=69s) | **Por qué funciona el deep learning hoy** | Se explican los tres motivos del auge: el cómputo en GPUs, la disponibilidad de grandes volúmenes de datos y los nuevos algoritmos. |
| [02:48](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=168s) | **Regresión logística para detectar gatos** | Se plantea la clasificación binaria de gatos, se aplana la imagen de 64x64x3 en un vector y se define el modelo sigmoide de w y b. |
| [08:20](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=500s) | **Entrenamiento con pérdida logística y gradient descent** | Se explica el proceso de entrenamiento: inicializar parámetros, minimizar la pérdida logística con gradient descent y luego predecir. |
| [10:23](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=623s) | **Conteo de parámetros, neurona y arquitectura** | Se cuentan los parámetros del modelo (pesos y sesgo), se define la neurona como lineal más activación y el modelo como arquitectura más parámetros. |
| [13:35](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=815s) | **Detección de varios animales con tres neuronas** | Se extiende el modelo a gato, león e iguana con tres neuronas independientes, y se discute por qué esa salida sigue siendo robusta con etiquetas múltiples. |
| [23:59](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=1439s) | **Clases excluyentes y motivación para softmax** | Se analiza el caso en que solo puede haber un animal por imagen, con el problema del desbalance de clases, y se introduce softmax como alternativa. |
| [26:11](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=1571s) | **Softmax y su función de pérdida cross-entropy** | Se escribe la fórmula de softmax, se muestra que las salidas suman 1 y se deriva la softmax cross-entropy para entrenar las tres neuronas. |
| [36:47](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=2207s) | **Cambios de salida para predecir valores continuos** | Se discute cómo adaptar la red a regresión: reemplazar la sigmoide por una función lineal o ReLU y usar una pérdida tipo L2. |
| [41:11](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=2471s) | **Capas ocultas y redes fully connected** | Se define capa de entrada, oculta y de salida, se explica qué aprenden las capas profundas (bordes, partes, caras) y el ejemplo de predicción de precios de casas. |
| [51:15](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=3075s) | **Forward propagation y dimensiones de las matrices** | Se escriben las ecuaciones de propagación hacia adelante capa por capa y se verifican las formas de los vectores y matrices de pesos. |
| [54:59](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=3299s) | **Batches, vectorización y broadcasting** | Se comparan SGD y batch gradient descent, se pasan las ecuaciones a batches de m ejemplos y se explica el broadcasting de los sesgos en numpy. |
| [1:03:05](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=3785s) | **Preguntas sobre PCA, bordes y arquitectura** | Se responde la diferencia con PCA, por qué las primeras capas detectan bordes y cómo elegir la cantidad de neuronas y capas con un conjunto de validación. |
| [1:07:57](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=4077s) | **Función de costo para la red completa** | Se define el costo J como el promedio de las pérdidas por ejemplo y se explica por qué derivar la pérdida o el costo da el mismo resultado. |
| [1:12:19](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=4339s) | **Backpropagation y regla de la cadena** | Se justifica el nombre backpropagation, se empieza derivando por la última capa y se reutilizan derivadas intermedias con la regla de la cadena. |
| [1:20:03](https://www.youtube.com/watch?v=MfIjxPh6Pys&t=4803s) | **Cierre y qué tocar en una red** | Se cierra avisando que la próxima clase continúa con backprop y que una red se ajusta cambiando activaciones y función de pérdida. |

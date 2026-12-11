# Statistical Learning: 10.R.1 Neural Networks in R and the MNIST data

**STATS-R — Statistical Learning with R** · Clase 75 de 104 · 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=Ut647c_aZoc)

## Resumen

El video es un laboratorio de R (Keras y TensorFlow vía RStudio) del capítulo 10 de STATS-R. Compara un modelo lineal, LASSO y redes neuronales sobre los datos Hitters, y luego entrena redes multicapa sobre el dataset MNIST de dígitos manuscritos, con accuracy de alrededor del 98%.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Keras y TensorFlow desde R, Operador pipe en R, Regresión lineal baseline, LASSO con cv.glmnet, Dropout, Stochastic gradient descent, Batch size y epochs, Sobreajuste y curvas de entrenamiento, Dataset MNIST, Escalado de variables, Softmax y categorical cross-entropy, Regresión logística multiclase como red sin capas ocultas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Ut647c_aZoc) | **Keras, TensorFlow y entorno de R Markdown** | Se presenta Keras como interfaz de R a TensorFlow en Python, los requisitos de instalación y el libro de referencia, junto con el uso de R Markdown en RStudio. |
| [02:38](https://www.youtube.com/watch?v=Ut647c_aZoc&t=158s) | **Baseline lineal sobre el dataset Hitters** | Se ajusta una regresión lineal para predecir salary en Hitters, se separa un conjunto de test y se calcula el error absoluto medio con la función with(). |
| [05:22](https://www.youtube.com/watch?v=Ut647c_aZoc&t=322s) | **Matriz de diseño y LASSO con cv.glmnet** | Se construye la matriz x con model.matrix y scale, sin intercepto, y se ajusta un LASSO con validación cruzada usando error absoluto medio. |
| [08:01](https://www.youtube.com/watch?v=Ut647c_aZoc&t=481s) | **Definición de una red de una capa oculta** | Se arma la arquitectura feedforward con 50 unidades ReLU, dropout de 0.4 y una salida lineal, usando keras_model_sequential y el operador pipe. |
| [11:39](https://www.youtube.com/watch?v=Ut647c_aZoc&t=699s) | **Compilación del modelo: pérdida y optimizador** | Se especifica el error cuadrático medio como pérdida y el optimizador por defecto, explicando que compile() comunica la configuración al objeto de Python. |
| [12:40](https://www.youtube.com/watch?v=Ut647c_aZoc&t=760s) | **Stochastic gradient descent, batch size y epochs** | Se explica que cada paso usa un mini-batch de 32 observaciones, que una epoch equivale a unos cinco pasos de gradiente y que el número de épocas se redujo a 600 para que tarde menos. |
| [14:15](https://www.youtube.com/watch?v=Ut647c_aZoc&t=855s) | **Curvas de entrenamiento y regularización** | Se interpretan las curvas de pérdida y error absoluto de entrenamiento y validación, se observa que no hay sobreajuste y se discuten el learning rate y el rol del dropout. |
| [16:19](https://www.youtube.com/watch?v=Ut647c_aZoc&t=979s) | **Reanudar entrenamiento y reproducibilidad** | Se aclara que volver a ejecutar fit() continúa desde donde quedó, se compara el resultado con los mínimos cuadrados y se advierte que fijar la semilla no garantiza resultados idénticos en Keras. |
| [17:54](https://www.youtube.com/watch?v=Ut647c_aZoc&t=1074s) | **Carga y preprocesado del dataset MNIST** | Se cargan los 60.000 imágenes de entrenamiento y 10.000 de test, se aplanan los arreglos de 28x28 a vectores de 784 valores, se codifica la respuesta como categórica y se escalan los píxeles a [0, 1]. |
| [21:04](https://www.youtube.com/watch?v=Ut647c_aZoc&t=1264s) | **Red multicapa y conteo de parámetros** | Se define una red con dos capas ocultas de 256 y 128 unidades ReLU, dropout y una salida softmax de 10 clases, y se verifica el número de parámetros incluyendo los sesgos. |
| [23:40](https://www.youtube.com/watch?v=Ut647c_aZoc&t=1420s) | **Entrenamiento en MNIST con validation split** | Se compila con categorical cross-entropy, se entrena con batch de 128, 15 epochs y un validation split de 0.2, y se explica que esta pérdida equivale a la log-verosimilitud de la regresión logística multiclase. |
| [25:14](https://www.youtube.com/watch?v=Ut647c_aZoc&t=1514s) | **Tiempo de cómputo en una laptop** | Se comenta que el entrenamiento de unos 250.000 parámetros tarda unos 144 segundos en una MacBook Pro, y se atribuye el rendimiento al software y hardware de TensorFlow y Google. |
| [26:19](https://www.youtube.com/watch?v=Ut647c_aZoc&t=1579s) | **Accuracy del 98% en el conjunto de test** | Se define una función accuracy que compara las predicciones de predict_classes con la verdad y se obtiene 98% de accuracy sobre el test, usando pipe para pasar los resultados. |
| [27:22](https://www.youtube.com/watch?v=Ut647c_aZoc&t=1642s) | **Regresión logística multiclase como red sin capas ocultas** | Se explica que glmnet resulta lento con estos datos, por lo que la regresión logística multiclase se implementa como una red directa de entrada a salida con softmax, cuyo conteo de parámetros coincide con el modelo teórico. |
| [28:33](https://www.youtube.com/watch?v=Ut647c_aZoc&t=1713s) | **Comparación: regresión logística frente a la red** | Se entrena el modelo lineal por 30 epochs, que llega a cerca de 93% de accuracy frente al 98% de la red, y se discute que el SGD no alcanza exactamente el mínimo global, aunque el rendimiento sea parecido. |

# Statistical Learning: 10.R.4 Recurrent Neural Networks

**STATS-R — Statistical Learning with R** · Clase 78 de 104 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=bi34fBER1ds)

## Resumen

El video es el lab 10.R.4 de STATS-R y muestra cómo usar redes recurrentes (LSTM y RNN) con Keras en R. Primero aplica un RNN a clasificación de sentimiento de reseñas de películas y luego a predicción de series de tiempo del NYSE, comparándolo con modelos autorregresivos lineales y con una red neuronal aplanada. El cierre aclara que, en varios casos, los modelos simples rinden igual o mejor que el deep learning.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** RNN, LSTM, embedding, one-hot encoding, padding y truncamiento de secuencias, bag of words, modelo autorregresivo (AR), lags, R cuadrado, dropout, validación temporal, glmnet y LASSO, flatten de la red, Keras y TensorFlow

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bi34fBER1ds) | **Preparación de reseñas: longitud y padding** | Se mira la longitud promedio de los documentos (unas 178 palabras) y se fija un máximo de 500 palabras, truncando o rellenando las reseñas según corresponda. |
| [01:06](https://www.youtube.com/watch?v=bi34fBER1ds&t=66s) | **De bag of words a secuencias de palabras** | Se explica que un RNN usa el orden de las palabras, mientras que bag of words solo considera su presencia, y cada palabra se representa como un vector one-hot disperso de 10.000 dimensiones. |
| [02:09](https://www.youtube.com/watch?v=bi34fBER1ds&t=129s) | **Carga de datos y capa de embedding** | Se cargan los documentos como índices de palabras y se aprende una capa de embedding de 32 dimensiones que reemplaza al one-hot encoding durante el entrenamiento. |
| [03:11](https://www.youtube.com/watch?v=bi34fBER1ds&t=191s) | **Entrenamiento del RNN de sentimiento** | Se especifica una capa recurrente de 32 unidades con salida de sentimiento, se entrena por tres épocas con batch de 128 y se detiene por lentitud. |
| [04:20](https://www.youtube.com/watch?v=bi34fBER1ds&t=260s) | **El RNN rinde peor que el modelo de bag of words** | El RNN queda por debajo del glmnet y de la red neuronal sobre bag of words, por lo que se descarta esta versión. |
| [04:51](https://www.youtube.com/watch?v=bi34fBER1ds&t=291s) | **Series de tiempo del NYSE y partición temporal** | Se cargan los datos del NYSE (Dow Jones, log volume y log volatility) escalados, y se parte el dataset en entrenamiento y prueba respetando el orden temporal por la autocorrelación. |
| [05:56](https://www.youtube.com/watch?v=bi34fBER1ds&t=356s) | **Creación de lags para el modelo autorregresivo** | Se arma una función de lags para generar la matriz autorregresiva con rezagos de 1 a 5 días de las tres variables, y se eliminan las filas con datos faltantes al inicio. |
| [07:06](https://www.youtube.com/watch?v=bi34fBER1ds&t=426s) | **Regresión lineal autorregresiva con R cuadrado 41%** | Se ajusta un modelo lineal sobre los lags, se calcula el error cuadrático medio y se obtiene un R cuadrado de 41%. |
| [08:15](https://www.youtube.com/watch?v=bi34fBER1ds&t=495s) | **El día de la semana mejora el R cuadrado** | Agregar el día de la semana como factor sube el R cuadrado a 46%, lo que muestra que es una variable importante para predecir el volumen. |
| [08:47](https://www.youtube.com/watch?v=bi34fBER1ds&t=527s) | **Secuencias de lags como entrada del RNN** | Cada observación se transforma en una secuencia de longitud 5 donde cada paso tiene un vector de 3 medidas, con 6.046 días de entrenamiento. |
| [09:53](https://www.youtube.com/watch?v=bi34fBER1ds&t=593s) | **Ajuste del RNN con dropout y sus limitaciones** | Se entrena un RNN con dropout y 12 unidades ocultas, que comparte pesos entre pasos y se diferencia de un AR no lineal; obtiene un R cuadrado de 41%, sin mejorar al AR simple y sin incluir el día de la semana. |
| [12:03](https://www.youtube.com/watch?v=bi34fBER1ds&t=723s) | **Red neuronal aplanada iguala al modelo AR** | Se aplana la estructura de features del modelo autorregresivo y se ajusta una red neuronal común, que logra el mismo rendimiento que el AR, incluso con día de la semana. |
| [13:35](https://www.youtube.com/watch?v=bi34fBER1ds&t=815s) | **Cuándo conviene un modelo simple frente al deep learning** | Los docentes concluyen que el modelo AR, más simple y explicable, rinde igual que las redes, mientras que en imágenes las redes siguen siendo la mejor opción. |
| [14:05](https://www.youtube.com/watch?v=bi34fBER1ds&t=845s) | **Cierre del lab y alternativas: PyTorch y Torch** | Se resume lo hecho con Keras y TensorFlow y se anuncian versiones en PyTorch y en el paquete Torch para R, desarrollado por RStudio. |

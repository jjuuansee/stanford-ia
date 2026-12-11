# Lecture 3 – Neural Networks

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 3 de 22 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=8CWyBNX6eDo)

## Resumen

La clase repasa los fundamentos de las redes neuronales: clasificación lineal con softmax, función de pérdida cross entropy y gradiente descendente, hasta llegar a las redes multicapa y sus no linealidades. Después aplica esas ideas a Named Entity Recognition con modelos de ventana y desarrolla el cálculo matricial (Jacobianos y regla de la cadena) como base para el backpropagation.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** softmax classifier, regresión logística, cross entropy loss, gradiente descendente estocástico, word embeddings como parámetros, neurona artificial, funciones de activación no lineales, Named Entity Recognition, window classification, cálculo matricial, Jacobiano, regla de la cadena, backpropagation, error signal (delta)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=4s) | **Logística del curso y plan de la clase** | Se presenta la semana 2, el estado de las tareas (homework 1 y 2) y el plan general de la clase sobre redes neuronales. |
| [06:52](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=412s) | **Clasificadores lineales: softmax y regresión logística** | Se define el problema de clasificación con datos etiquetados, los pesos por clase y la decisión softmax, que es casi equivalente a la regresión logística. |
| [10:38](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=638s) | **Función de pérdida: negative log-likelihood y cross entropy** | Se explica por qué se minimiza la log-probabilidad negativa, la relación con cross entropy y su uso con etiquetas suaves en semi-supervised learning. |
| [16:37](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=997s) | **Entrenamiento del clasificador lineal con gradiente descendente** | Se pasa a notación matricial para los pesos W y se describe cómo el gradiente desplaza la frontera lineal que separa las clases. |
| [18:46](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=1126s) | **Limitaciones lineales y motivación de redes profundas** | Se argumenta que los clasificadores lineales (alto sesgo) no alcanzan para señales naturales complejas, y que las redes multicapa pueden aprender fronteras muy no lineales. |
| [21:29](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=1289s) | **Word embeddings como parámetros aprendidos** | Se propone tratar las representaciones de palabras como parámetros del modelo que se optimizan junto con los pesos, equivalente a una capa one-hot más una matriz de lexicón. |
| [25:47](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=1547s) | **Neurona artificial y su relación con regresión logística** | Se describe la inspiración biológica de la neurona, su modelo matemático con pesos, bias y activación, y cómo equivale a una unidad de regresión logística binaria. |
| [31:02](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=1862s) | **Redes multicapa, representación aprendida e historia** | Se muestra cómo una capa oculta puede autoorganizarse para aprender representaciones útiles para la tarea final y se repasan las tres etapas históricas de las redes neuronales. |
| [35:16](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=2116s) | **Capas totalmente conectadas y necesidad de no linealidades** | Se escribe una capa densa en notación matricial con bias y función de activación elemento a elemento, y se muestra que sin no linealidades varias capas lineales colapsan en una sola. |
| [42:17](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=2537s) | **Named Entity Recognition: tarea y casos difíciles** | Se presenta NER como clasificación de palabras en contexto, con codificación BIO, y se muestran ejemplos ambiguos de límites, existencia y tipo de entidad. |
| [46:55](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=2815s) | **Clasificación de palabras en ventana de contexto** | Se explica por qué promediar word vectors pierde la posición y se propone concatenar los vectores de una ventana alrededor de la palabra a clasificar. |
| [50:13](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=3013s) | **Modelo de ventana de Collobert y Weston** | Se describe un modelo de dos capas ocultas que devuelve un score para la ventana, mostrando cómo la capa oculta captura interacciones no lineales entre palabras. |
| [54:01](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=3241s) | **Cálculo matricial: gradientes, Jacobianos y regla de la cadena** | Se define el gradiente como vector de derivadas parciales y el Jacobiano para capas con muchas entradas y salidas, y se usa la regla de la cadena como producto de Jacobianos. |
| [1:06:48](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=4008s) | **Gradientes del score de la red respecto de b** | Se descompone la red en una secuencia de funciones y se aplica la regla de la cadena para obtener el gradiente del score respecto del bias, usando Jacobianos de activación elemento a elemento. |
| [1:12:11](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=4331s) | **Error signal (delta) y gradiente respecto de W** | Se introduce delta como señal de error compartida que se reutiliza para W y b, y se obtiene el gradiente de W como producto externo entre delta y la entrada, respetando la shape convention. |
| [1:17:40](https://www.youtube.com/watch?v=8CWyBNX6eDo&t=4660s) | **Cierre: hacia backpropagation automático en frameworks** | Se cierra señalando que el objetivo es automatizar y optimizar estos cálculos de derivadas, como hacen TensorFlow y PyTorch, y que el tema se profundiza en la próxima clase. |

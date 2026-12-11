# Lecture 12 - Bias and Variance & Regularization

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 12 de 23 · 1 h 55 min · [Ver en YouTube](https://www.youtube.com/watch?v=XhyOAX6oSX4)

## Resumen

La clase explica el trade-off entre bias y variance como núcleo del error de generalización, mostrando con ejemplos de regresión y clasificación cuándo un modelo subajusta o sobreajusta. Después presenta cross-validation y la separación entre train, validación y test para elegir hiperparámetros. Cierra con la regularización L2 y su interpretación bayesiana como estimación MAP con un prior gaussiano.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** bias-variance trade-off, error de generalización, irreducible error, underfitting y overfitting, varianza del estimador, consistencia de estimadores, cross-validation, hold-out y k-fold, leave-one-out, regularización L2 (ridge), estimación MAP, prior gaussiano

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XhyOAX6oSX4) | **Introducción y temas de la clase** | Se presentan los temas del día (bias-variance, model selection y regularización) y su importancia en machine learning. |
| [00:35](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=35s) | **Repaso de redes neuronales y backpropagation** | Se resume que las redes son composiciones de modelos simples con no linealidades, que no son convexas y que backpropagation es la regla de la cadena. |
| [03:44](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=224s) | **Teorema de aproximación universal y expresividad** | Se introduce el teorema de aproximación universal y se plantea si una alta expresividad del modelo es buena o mala. |
| [04:48](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=288s) | **Underfitting y overfitting con features polinómicas** | Se muestran ajustes de regresión y regresión logística con distintos grados polinómicos para ilustrar subajuste y sobreajuste. |
| [07:36](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=456s) | **Error de generalización: bias y variance intuitivos** | Se define el error de generalización como el error sobre datos no vistos y se describe bias como sesgo por expresividad limitada y varianza como sensibilidad a la muestra finita. |
| [14:12](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=852s) | **Descomposición bias-variance con error cuadrático** | Se deriva el error esperado con squared loss en tres componentes: irreducible error, bias al cuadrado y varianza. |
| [18:48](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=1128s) | **Irreducible error y varianza entre muestras** | Se explica que el ruido de los datos fija un piso de error y que la varianza mide cuánto cambia la predicción al cambiar el training set. |
| [26:21](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=1581s) | **Cómo el tamaño de la muestra reduce la varianza** | Se muestra con el ejemplo polinómico de grado 20 que, con más datos, la varianza entre experimentos baja aunque los datos sigan siendo ruidosos. |
| [28:24](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=1704s) | **Bias y variance en estadística clásica** | Se plantea la visión clásica donde el estimador de un parámetro theta tiene distribución de muestreo, con sesgo y varianza definidos respecto de theta*. |
| [44:02](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=2642s) | **Estimadores consistentes y sesgo del MLE gaussiano** | Se define estimador consistente y se muestra que el MLE de la varianza gaussiana es sesgado pero consistente, comparado con la versión insesgada con n-1. |
| [51:26](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=3086s) | **Visualización bias-variance para predicción** | Se describe cómo varían las hipótesis entre experimentos alrededor de la función verdadera y se aclara que underfitting suele asociarse a alto bias y overfitting a alta varianza. |
| [1:08:21](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=4101s) | **Cross-validation e hiperparámetros** | Se introduce cross-validation como forma de estimar el error de generalización y elegir hiperparámetros usando un conjunto de validación. |
| [1:14:43](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=4483s) | **Conjuntos de train, validación y test** | Se explica el rol de cada partición y por qué el training error es optimista, además de la metáfora del dataset que se 'pudre' al usarlo repetidamente. |
| [1:17:55](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=4675s) | **Múltiples validation sets y paradoja del test** | Se discute cómo rotar validation sets y qué hacer si el test set da malos resultados, reconociendo la paradoja de usarlo más de una vez. |
| [1:21:13](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=4873s) | **Reentrenar con todos los datos y tamaño del dataset** | Se responde si conviene reentrenar con el training set completo tras elegir hiperparámetros, según el tamaño del dataset y la sensibilidad del modelo. |
| [1:23:26](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=5006s) | **Hold-out, k-fold y leave-one-out** | Se describen los esquemas hold-out, k-fold y leave-one-out, y cuándo conviene cada uno según el tamaño del dataset. |
| [1:30:30](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=5430s) | **Bootstrap frente a cross-validation** | Se explica que bootstrap sirve para estimar distribuciones de parámetros e intervalos de confianza, pero no para medir generalización. |
| [1:32:07](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=5527s) | **Motivación de la regularización** | Se muestra que los coeficientes theta grandes producen funciones muy oscilantes y que se busca favorecer hipótesis más suaves. |
| [1:35:27](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=5727s) | **Regularización L2 y L1 con lambda** | Se agrega un término de penalización sobre la norma de theta a la función de costo, con lambda como peso relativo, y se mencionan las variantes L2 y L1. |
| [1:40:22](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=6022s) | **Por qué MLE no sirve para ajustar lambda** | Se aclara que MLE daría lambda igual a cero porque minimizar la pérdida sin penalización lo empuja a cero, por lo que lambda se elige con cross-validation. |
| [1:42:35](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=6155s) | **Interpretación bayesiana: posterior y MAP** | Se revisa la posterior sobre theta y la posterior predictiva, y se explica que en la práctica se usa la estimación MAP como moda de la posterior. |
| [1:47:05](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=6425s) | **Prior gaussiano equivale a regularización L2** | Se deriva que maximizar la posterior con prior normal centrada en cero es equivalente a agregar una penalización L2 al MLE. |
| [1:54:24](https://www.youtube.com/watch?v=XhyOAX6oSX4&t=6864s) | **Priors planos y confianza en la prior** | Se explica que la varianza del prior refleja cuán fuerte es la creencia de que los parámetros están cerca de cero, y que un prior plano no regulariza. |

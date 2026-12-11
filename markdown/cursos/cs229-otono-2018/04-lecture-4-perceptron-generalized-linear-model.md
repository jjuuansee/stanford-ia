# Lecture 4 - Perceptron & Generalized Linear Model

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 4 de 21 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=iZTeva0WSTQ)

## Resumen

La clase presenta el perceptrón como antecedente histórico de la regresión logística y después desarrolla las familias exponenciales, que permiten unificar distintos modelos bajo el marco de los modelos lineales generalizados (GLM). Cierra con la regresión softmax para clasificación multiclase, interpretada como minimización de entropía cruzada.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Perceptrón, Función escalón vs. sigmoide, Regla de actualización del perceptrón, Familia exponencial, Parámetro natural y log-partition function, Estadístico suficiente, Modelo lineal generalizado (GLM), Función de respuesta canónica, Regresión logística como caso de GLM, Regresión softmax, Vector one-hot, Entropía cruzada

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iZTeva0WSTQ) | **Logística del curso: PS1 y entregas en Gradescope** | Se anuncian la fecha de entrega del problem set 1, la política de late days y cómo subir la parte escrita y la de programación. |
| [01:07](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=67s) | **Perceptrón: función escalón y regla de actualización** | Se compara la sigmoide con la función escalón del perceptrón y se muestra que ambos comparten la misma regla de actualización de los pesos. |
| [06:02](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=362s) | **Perceptrón: interpretación geométrica de la actualización** | Se explica que sumar o restar x a theta rota el hiperplano separador para clasificar bien los ejemplos mal clasificados, usando el producto punto. |
| [12:29](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=749s) | **Perceptrón: historia, limitaciones y entrenamiento** | Se explica por qué el perceptrón no se usa hoy en la práctica, la crítica de Minsky sobre sus límites y cómo decidir cuándo detener el entrenamiento. |
| [14:33](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=873s) | **Familias exponenciales: definición y componentes** | Se presenta la forma general de la PDF con sus términos eta, T(y), b(y) y a(eta), y el rol de la log-partition function como constante de normalización. |
| [21:58](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=1318s) | **Bernoulli como miembro de la familia exponencial** | Se reescribe la PDF de Bernoulli en la forma exponencial, se identifican b, T y a, y se obtiene la relación entre eta y phi (función logística). |
| [28:41](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=1721s) | **Gaussiana de varianza fija como familia exponencial** | Se muestra que la Gaussiana con varianza 1 pertenece a la familia exponencial, con eta igual a la media mu y a(eta) igual a eta cuadrado sobre 2. |
| [32:24](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=1944s) | **Propiedades: concavidad, media y varianza** | Se explica que la log-verosimilitud es cóncava en eta y que la media y la varianza se obtienen derivando la log-partition function. |
| [35:38](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=2138s) | **Modelos lineales generalizados: supuestos de diseño** | Se define el GLM con dos supuestos: y condicionada a x pertenece a una familia exponencial y el parámetro natural es theta transpose x. |
| [42:41](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=2561s) | **GLM: hipótesis como esperanza y entrenamiento por máxima verosimilitud** | Se aclara que la predicción es la media de la distribución, que theta es lo que se aprende y que el entrenamiento consiste en maximizar la verosimilitud respecto de theta. |
| [48:20](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=2900s) | **Regla de actualización común para todos los GLM** | Se muestra que la regla theta_j += alpha (y_i - h(x_i)) x_ij es la misma para cualquier distribución de la familia exponencial, cambiando solo h, y se mencionan batch y Newton. |
| [51:58](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=3118s) | **Terminología: respuesta canónica y tres parametrizaciones** | Se definen la función de respuesta canónica y el link canónico, y se distinguen los parámetros del modelo theta, los naturales eta y los canónicos. |
| [56:21](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=3381s) | **Regresión logística como caso particular de GLM** | Se deduce que la función logística aparece de forma natural al elegir Bernoulli como distribución de la salida, en lugar de introducirla de manera ad hoc. |
| [58:34](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=3514s) | **Elección de la distribución según el tipo de tarea** | Se responde que la distribución depende del problema: Gaussiana para valores reales, Bernoulli para binarios y Poisson para conteos. |
| [1:00:09](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=3609s) | **Visualización de supuestos en regresión y clasificación** | Se ilustra el proceso generativo asumido: un modelo lineal define la media o la probabilidad para cada x, y el entrenamiento busca el theta más probable para los datos. |
| [1:07:57](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=4077s) | **Softmax: one-hot y un vector de parámetros por clase** | Se plantea la clasificación multiclase con etiquetas one-hot y un vector theta por clase, generalizando la regresión logística. |
| [1:12:53](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=4373s) | **Softmax: hiperplanos por clase y scores lineales** | Se muestra cómo cada clase tiene su hiperplano y cómo se calculan los logits theta_k transpose x para un ejemplo nuevo. |
| [1:16:16](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=4576s) | **Softmax: exponenciación y normalización a probabilidades** | Se transforman los logits en una distribución de probabilidad mediante exponenciación y normalización, obteniendo la salida del hipótesis. |
| [1:18:59](https://www.youtube.com/watch?v=iZTeva0WSTQ&t=4739s) | **Entropía cruzada como función de pérdida en softmax** | Se plantea minimizar la entropía cruzada entre la distribución one-hot y la predicha, lo que lleva a la pérdida menos log de la probabilidad de la clase correcta, y se cierra con preguntas. |

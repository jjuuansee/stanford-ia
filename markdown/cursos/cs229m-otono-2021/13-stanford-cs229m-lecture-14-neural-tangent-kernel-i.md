# Stanford CS229M - Lecture 14: Neural Tangent Kernel, Implicit regularization of gradient descent

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 13 de 20 · 1 h 33 min · [Ver en YouTube](https://www.youtube.com/watch?v=xpT1ymwCk9w)

## Resumen

La clase retoma el análisis de Neural Tangent Kernel (NTK) y prueba que, bajo ciertas condiciones, optimizar una red con GD se parece a optimizar un modelo lineal sobre features fijas. Después muestra las limitaciones del NTK frente a la regularización de las redes y presenta la regularización implícita: en regresión lineal sobreparametrizada, GD desde inicialización cero converge a la solución de norma mínima.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Neural Tangent Kernel (NTK), Descenso por gradiente (GD), Cota del error con beta sobre sigma al cuadrado, Decaimiento exponencial del error, Sobreparametrización, Regularización implícita, Solución de norma mínima, Pseudoinversa vía SVD, Inicialización en cero, Features fijas vs. features aprendidas, Norma L2 vs. L1 (SVM), Complejidad muestral

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xpT1ymwCk9w) | **Repaso de NTK y chequeo de audio** | Se recuerdan los pasos previos del análisis NTK, con la cota de la vecindad y el error de aproximación, mientras el docente verifica que el audio se grabe. |
| [05:00](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=300s) | **Motivación del paso 3 del análisis** | Se explica por qué importa probar que optimizar la red equivale a optimizar g_theta, y qué implica que el resultado sea útil sólo como herramienta técnica. |
| [08:00](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=480s) | **Recurrencia del residuo en regresión lineal** | Se deriva la actualización de GD sobre el residuo del modelo lineal g_theta y se reescribe como una iteración con la matriz I menos eta phi phi transpuesta. |
| [14:30](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=870s) | **Convergencia exponencial y cota del operador** | Se acota la norma de operador de I menos eta phi phi transpuesta usando los valores singulares, para obtener un decaimiento exponencial del error con la tasa eta sigma al cuadrado. |
| [21:05](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=1265s) | **Del caso lineal al teorema para la red** | Se enuncia el teorema para f_theta con la condición beta sobre sigma al cuadrado chica, y se señala que la diferencia clave es que la matriz phi cambia con el tiempo. |
| [30:30](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=1830s) | **Aproximación de primer orden de la red** | Se hace un Taylor de primer orden alrededor de theta_t para escribir la actualización de la predicción, despreciando el término de orden eta cuadrado. |
| [37:00](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=2220s) | **Control inductivo de la distancia a theta 0** | Se demuestra por inducción que theta_t se mantiene cerca de theta_0, usando que existe un mínimo global dentro de esa vecindad. |
| [44:40](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=2680s) | **Preguntas sobre decaimiento y relación con el kernel** | Se responde que el decaimiento exponencial no es indispensable: un decaimiento polinomial también permite mantenerse en la vecindad si existe un mínimo global allí. |
| [48:28](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=2908s) | **Limitaciones del NTK frente a las redes** | Se plantea que el NTK sólo llega hasta el rendimiento de los métodos kernel, y que el régimen NTK no captura todo el poder de las redes. |
| [51:15](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=3075s) | **Ejemplo: producto de dos coordenadas** | Se define una tarea y = x1 por x2 sobre datos gaussianos, no linealmente separable, para mostrar que un kernel con features fijas tiene dificultades. |
| [56:10](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=3370s) | **Norma L2 vs. L1: features densas y dispersas** | Se muestra que la red con regularización elige cuatro neuronas ReLU adecuadas, mientras el NTK con norma L2 usa combinaciones densas, y por eso requiere más muestras. |
| [1:03:08](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=3788s) | **Regularización implícita y preferencias del optimizador** | Se recuerda que hay múltiples mínimos globales y que cada optimizador, inicialización y learning rate puede preferir uno distinto, lo que motiva estudiar la regularización implícita. |
| [1:07:26](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=4046s) | **Regresión lineal sobreparametrizada y mínimos globales** | Se plantea regresión lineal con más parámetros que datos, se caracterizan todos los mínimos globales con pérdida cero y se explica por qué la sobreparametrización es necesaria. |
| [1:12:00](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=4320s) | **Pseudoinversa vía SVD** | Se repasan las propiedades de la pseudoinversa a partir de la SVD y se verifica que X pseudoinversa por X es la proyección sobre el espacio fila de X. |
| [1:16:30](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=4590s) | **GD desde cero converge a la norma mínima** | Se prueba que GD con inicialización en cero y learning rate chico converge a la solución de norma mínima, porque todas las actualizaciones quedan en el espacio generado por los datos. |
| [1:25:30](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=5130s) | **Intuición geométrica y rol de la inicialización** | Se ilustra con una figura que el optimizador se mueve sólo en el espacio de los datos y choca con el plano de soluciones en el punto de norma mínima, y se aclara que con otra inicialización la preferencia cambia. |
| [1:29:18](https://www.youtube.com/watch?v=xpT1ymwCk9w&t=5358s) | **No linealidad y ecuaciones diferenciales** | Se discute si el resultado se extiende a modelos no lineales, se aclara que las herramientas de álgebra lineal no se trasladan directamente y que el límite de learning rate infinitesimal es el caso difícil. |

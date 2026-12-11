# Stanford CS229: Machine Learning - Linear Regression and Gradient Descent |  Lecture 2 (Autumn 2018)

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 2 de 21 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=4b4MUYve_U8)

## Resumen

La clase introduce el aprendizaje supervisado con el ejemplo de predicción de precios de casas y define la hipótesis lineal, la función de costo de mínimos cuadrados y el algoritmo de gradient descent, en sus variantes batch y stochastic. Luego deriva la ecuación normal como solución cerrada de la regresión lineal, usando notación matricial.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Aprendizaje supervisado, Regresión lineal, Hipótesis h_theta(x), Parámetros theta, Función de costo J(theta), Mínimos cuadrados, Gradient descent, Learning rate, Batch gradient descent, Stochastic gradient descent, Ecuación normal, Matriz de diseño

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4b4MUYve_U8) | **Introducción al aprendizaje supervisado y regresión** | Se presenta el plan de la clase y se explica la diferencia entre regresión y clasificación con el ejemplo de ALVINN. |
| [02:12](https://www.youtube.com/watch?v=4b4MUYve_U8&t=132s) | **Ejemplo de precios de casas y flujo de entrenamiento** | Se usa un dataset de casas de Portland para mostrar cómo un algoritmo de aprendizaje toma un training set y devuelve una hipótesis. |
| [04:21](https://www.youtube.com/watch?v=4b4MUYve_U8&t=261s) | **Hipótesis lineal con varias features** | Se define la hipótesis como función lineal (affine) de las features, incluyendo el término x0 = 1 y el vector de parámetros theta. |
| [08:34](https://www.youtube.com/watch?v=4b4MUYve_U8&t=514s) | **Notación de ejemplos, features y parámetros** | Se fijan los símbolos m, n, x^(i), y^(i) y la terminología de features, target variable y parámetros. |
| [12:51](https://www.youtube.com/watch?v=4b4MUYve_U8&t=771s) | **Elección de parámetros y función de costo** | Se plantea elegir theta para que h(x) se acerque a y, definiendo J(theta) como la suma de errores cuadráticos con el factor 1/2. |
| [17:41](https://www.youtube.com/watch?v=4b4MUYve_U8&t=1061s) | **Intuición visual de gradient descent** | Se explica con una superficie de costo y una analogía de bajar una colina dando pasos en la dirección de máxima pendiente. |
| [22:36](https://www.youtube.com/watch?v=4b4MUYve_U8&t=1356s) | **Regla de actualización y learning rate** | Se escribe la actualización theta_j := theta_j - alpha * derivada parcial de J y se introduce el learning rate alpha. |
| [26:51](https://www.youtube.com/watch?v=4b4MUYve_U8&t=1611s) | **Cálculo de la derivada parcial del costo** | Se deriva la derivada parcial de J respecto de theta_j para un ejemplo, usando la regla de la cadena, y luego se extiende a todos los ejemplos. |
| [31:43](https://www.youtube.com/watch?v=4b4MUYve_U8&t=1903s) | **Batch gradient descent y convexidad del costo** | Se presenta el algoritmo batch con la suma sobre los m ejemplos y se explica que J es cuadrática, sin óptimos locales. |
| [36:30](https://www.youtube.com/watch?v=4b4MUYve_U8&t=2190s) | **Ajuste del learning rate y visualización de la recta** | Se explica cómo probar valores de alpha en escala exponencial y se muestra cómo la recta se ajusta a los datos en cada iteración. |
| [39:08](https://www.youtube.com/watch?v=4b4MUYve_U8&t=2348s) | **Por qué se resta el gradiente** | Se responde a una pregunta con el ejemplo de una función cuadrática para mostrar que hay que restar el gradiente para bajar el costo. |
| [40:41](https://www.youtube.com/watch?v=4b4MUYve_U8&t=2441s) | **Limitaciones de batch gradient descent con big data** | Se explica que batch recorre todo el dataset en cada paso, lo que lo vuelve muy costoso con datasets grandes. |
| [44:21](https://www.youtube.com/watch?v=4b4MUYve_U8&t=2661s) | **Stochastic gradient descent: actualización por ejemplo** | Se describe SGD, que actualiza theta con el gradiente de un solo ejemplo, y se ilustra su trayectoria ruidosa hacia el mínimo. |
| [47:35](https://www.youtube.com/watch?v=4b4MUYve_U8&t=2855s) | **SGD en la práctica: learning rate y criterio de parada** | Se discuten las oscilaciones de SGD, la conveniencia de bajar el learning rate, mini-batch y cómo monitorear J para detener el entrenamiento. |
| [52:29](https://www.youtube.com/watch?v=4b4MUYve_U8&t=3149s) | **Motivación de la ecuación normal** | Se presenta la ecuación normal como solución directa, en un solo paso, válida solo para regresión lineal. |
| [55:14](https://www.youtube.com/watch?v=4b4MUYve_U8&t=3314s) | **Notación de derivadas respecto de vectores y matrices** | Se define la derivada de una función de vector o de matriz como una matriz con las derivadas parciales de cada elemento. |
| [1:01:49](https://www.youtube.com/watch?v=4b4MUYve_U8&t=3709s) | **Traza de matrices y sus propiedades** | Se define la traza como suma de la diagonal y se enuncian propiedades como traza(AB)=traza(BA) y la derivada de traza(AB). |
| [1:07:44](https://www.youtube.com/watch?v=4b4MUYve_U8&t=4064s) | **Función de costo en forma matricial** | Se construyen la matriz de diseño X y el vector y para expresar J(theta) como un producto matricial de errores. |
| [1:13:17](https://www.youtube.com/watch?v=4b4MUYve_U8&t=4397s) | **Derivación de la ecuación normal** | Se deriva el gradiente de J, se iguala a cero y se obtiene X^T X theta = X^T y, con theta = (X^T X)^-1 X^T y. |
| [1:17:11](https://www.youtube.com/watch?v=4b4MUYve_U8&t=4631s) | **Preguntas finales sobre inversibilidad y learning rate** | Se responde qué pasa si X^T X no es invertible (features redundantes, uso de pseudo-inversa) y cómo elegir el learning rate, y se cierra la clase. |

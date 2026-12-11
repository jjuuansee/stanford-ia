# Lecture 4 - Linear Regression

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 4 de 23 · 1 h 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=lNHaZlZJATw)

## Resumen

La clase repasa los prerequisitos del curso y presenta el aprendizaje supervisado, con regresión y clasificación como problemas centrales. Luego desarrolla regresión lineal: la función de costo de error cuadrático, gradient descent y SGD, la solución cerrada por ecuaciones normales, y su interpretación probabilística (máxima verosimilitud) y geométrica (proyección).

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Aprendizaje supervisado, Regresión lineal, Clasificación binaria, Función de costo (error cuadrático), Gradient descent, Learning rate, Stochastic gradient descent (SGD), Mini-batch gradient descent, Ecuaciones normales, Máxima verosimilitud, Ruido gaussiano, Proyección sobre el espacio columna

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lNHaZlZJATw) | **Repaso de prerequisitos del curso** | Se repasan álgebra lineal, cálculo matricial, probabilidad y maximum likelihood estimation con el ejemplo de la gaussiana multivariada. |
| [02:09](https://www.youtube.com/watch?v=lNHaZlZJATw&t=129s) | **Aprendizaje supervisado: regresión y clasificación** | Se define el aprendizaje supervisado como aprender un mapeo de x a y y se ilustran regresión (precio de casas) y clasificación con hiperplanos. |
| [07:36](https://www.youtube.com/watch?v=lNHaZlZJATw&t=456s) | **Notación y terminología del aprendizaje supervisado** | Se fijan los símbolos n, d, x^i e y^i, la diferencia entre el superíndice de ejemplo y las potencias, y los términos input, label y ground truth. |
| [10:53](https://www.youtube.com/watch?v=lNHaZlZJATw&t=653s) | **Esquema general: training set, algoritmo y test** | Se describe el flujo training set, learning algorithm, modelo aprendido y predicción sobre x_test, con la idea de generalizar a ejemplos nunca vistos. |
| [13:37](https://www.youtube.com/watch?v=lNHaZlZJATw&t=817s) | **Regresión lineal: hipótesis lineal y notación con intercepto** | Se define la familia de hipótesis lineales h_Theta(x), se incorpora el término de intercepto x_0 = 1 y se escribe en forma vectorial como Theta transpose x. |
| [18:48](https://www.youtube.com/watch?v=lNHaZlZJATw&t=1128s) | **Función de costo de error cuadrático** | Se define el costo J(Theta) como la suma de errores cuadráticos sobre el training set, se discute el factor 1/2 y el 1/n, y se plantea el argmin. |
| [24:14](https://www.youtube.com/watch?v=lNHaZlZJATw&t=1454s) | **Gradient descent: visualización con contour plots** | Se presenta gradient descent como algoritmo numérico y se interpreta el costo en el espacio de parámetros mediante curvas de nivel, con preguntas sobre unicidad del mínimo. |
| [30:53](https://www.youtube.com/watch?v=lNHaZlZJATw&t=1853s) | **Regla de actualización, learning rate y convergencia** | Se explica la actualización Theta(t+1) = Theta(t) - alpha * gradiente, el rol del learning rate y los criterios prácticos para decidir cuándo detenerse. |
| [45:02](https://www.youtube.com/watch?v=lNHaZlZJATw&t=2702s) | **Gradient descent aplicado a regresión lineal** | Se reemplaza el costo general por el de regresión lineal, se expande la derivada y se verifican las dimensiones de la regla de actualización. |
| [54:27](https://www.youtube.com/watch?v=lNHaZlZJATw&t=3267s) | **SGD: definición y motivación computacional** | Se motiva Stochastic gradient descent por el costo de recorrer todo el training set en cada paso y se define la versión que usa un ejemplo muestreado. |
| [58:28](https://www.youtube.com/watch?v=lNHaZlZJATw&t=3508s) | **SGD: intuición de trayectorias y convergencia** | Se compara la trayectoria suave de gradient descent con la trayectoria ruidosa de SGD, que termina en una región cercana al mínimo cuyo radio depende de alpha. |
| [1:02:17](https://www.youtube.com/watch?v=lNHaZlZJATw&t=3737s) | **Ruido de SGD, momentum y mini-batch** | Se discute cómo reducir el ruido con momentum, cómo recorrer el training set en orden barajado y el uso de mini-batches en redes neuronales. |
| [1:08:44](https://www.youtube.com/watch?v=lNHaZlZJATw&t=4124s) | **Solución cerrada: ecuaciones normales** | Se vectoriza el costo con la matriz de diseño X, se deriva el gradiente igualado a cero y se obtiene Theta = (X^T X)^-1 X^T y. |
| [1:21:45](https://www.youtube.com/watch?v=lNHaZlZJATw&t=4905s) | **Interpretación probabilística con ruido gaussiano** | Se modela y^i = Theta^T x^i + epsilon^i con epsilon gaussiano de media cero, lo que define la densidad condicional de y dado x. |
| [1:30:02](https://www.youtube.com/watch?v=lNHaZlZJATw&t=5402s) | **Máxima verosimilitud y equivalencia con mínimos cuadrados** | Se escribe la log-verosimilitud bajo supuesto IID y se muestra que maximizarla equivale a minimizar el error cuadrático, con una pregunta sobre otras distribuciones de ruido y GLMs. |
| [1:39:15](https://www.youtube.com/watch?v=lNHaZlZJATw&t=5955s) | **Interpretación geométrica: proyección sobre el espacio columna** | Se interpreta la solución como la proyección ortogonal de y sobre el subespacio generado por las columnas de X, con justificación por Pitágoras. |

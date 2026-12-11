# Machine Learning 1 - Linear Classifiers, SGD

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 2 de 19 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=zrT2qETJilw)

## Resumen

La clase introduce los predictores lineales como base de los modelos de reflex, explicando feature vectors, weight vectors y el score que determina la clasificación. Después plantea el aprendizaje como minimización de una loss function y desarrolla gradient descent y stochastic gradient descent (SGD), con una implementación en Python sobre datos sintéticos.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Predictor lineal, Feature vector (Phi), Weight vector, Score (producto punto), Decision boundary, Margin, Residual, Zero-one loss, Squared loss, Hinge loss, Gradient descent, Stochastic gradient descent (SGD), Step size

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zrT2qETJilw) | **Recap de la clase anterior y plan de la sesión** | Se repasan los tipos de modelos del curso y se presenta el plan: predictores lineales, loss minimization y SGD. |
| [01:05](https://www.youtube.com/watch?v=zrT2qETJilw&t=65s) | **Tipos de problemas de predicción y ejemplo de spam** | Se define el problema de clasificación de spam y se distinguen binary classification, regresión, multi-class, ranking y structured prediction. |
| [03:08](https://www.youtube.com/watch?v=zrT2qETJilw&t=188s) | **Datos de entrenamiento y modelado, inferencia y aprendizaje** | Se explican los ejemplos (x, y), el training set como especificación parcial del comportamiento y la diferencia entre modelar, inferir y aprender. |
| [05:13](https://www.youtube.com/watch?v=zrT2qETJilw&t=313s) | **Extracción de features para detectar direcciones de email** | Se usa como ejemplo predecir si un string es un email y se muestra cómo distintas propiedades del input se convierten en pares nombre-valor de features. |
| [08:58](https://www.youtube.com/watch?v=zrT2qETJilw&t=538s) | **Feature vector y notación Phi de x** | Se formaliza el feature map Phi(x) como un vector de d dimensiones, visto como un punto en un espacio de alta dimensión. |
| [10:36](https://www.youtube.com/watch?v=zrT2qETJilw&t=636s) | **Weight vector y score como producto punto** | Se interpreta cada peso como la contribución de una feature y se calcula el score como w · Phi(x), con preguntas sobre extracción manual e interpretación de pesos. |
| [15:27](https://www.youtube.com/watch?v=zrT2qETJilw&t=927s) | **Clasificador lineal: signo del score** | Se define el predictor lineal f(w) como el signo del score, con el caso de cero tratado por convención. |
| [17:34](https://www.youtube.com/watch?v=zrT2qETJilw&t=1054s) | **Interpretación geométrica y decision boundary** | Con un ejemplo en dos dimensiones se muestra que el vector de pesos define una frontera de decisión perpendicular, y que su magnitud no cambia la clasificación. |
| [23:39](https://www.youtube.com/watch?v=zrT2qETJilw&t=1419s) | **Aprendizaje como optimización de una loss** | Se separa qué se quiere computar (el problema de optimización definido por la loss) de cómo se computa (el algoritmo de optimización). |
| [25:16](https://www.youtube.com/watch?v=zrT2qETJilw&t=1516s) | **Margin y zero-one loss en clasificación binaria** | Se define el margin como score por y, se establece que hay error cuando el margin es menor o igual a cero y se grafica la zero-one loss. |
| [33:48](https://www.youtube.com/watch?v=zrT2qETJilw&t=2028s) | **Regresión lineal: residual y pérdidas cuadrática y absoluta** | Se define el residual como la diferencia entre predicción y target, y se comparan la squared loss, la absolute deviation loss y la Huber loss. |
| [39:04](https://www.youtube.com/watch?v=zrT2qETJilw&t=2344s) | **Train loss y trade-offs entre ejemplos** | Se promedia la loss sobre el training set para obtener la train loss, se discuten los trade-offs entre ejemplos y se responden preguntas sobre el origen histórico de la regresión. |
| [42:51](https://www.youtube.com/watch?v=zrT2qETJilw&t=2571s) | **Gradient descent: idea general y level curves** | Se visualiza la train loss en dos dimensiones con level curves y se explica que el gradiente apunta a la dirección de mayor aumento, por lo que se avanza en sentido opuesto. |
| [47:13](https://www.youtube.com/watch?v=zrT2qETJilw&t=2833s) | **Gradient descent y gradiente de least squares** | Se escribe el pseudocódigo de gradient descent con step size y se deriva el gradiente de la least squares regression, donde el residual controla la actualización. |
| [50:26](https://www.youtube.com/watch?v=zrT2qETJilw&t=3026s) | **Implementación de gradient descent en NumPy** | Se separan la función objetivo de los algoritmos y se pasa el código a vectores con NumPy para trabajar con dimensión d. |
| [53:05](https://www.youtube.com/watch?v=zrT2qETJilw&t=3185s) | **Datos sintéticos para validar el algoritmo** | Se generan datos artificiales a partir de un vector de pesos conocido (1, 2, 3, 4, 5) con ruido, para comprobar que el algoritmo recupera esos pesos. |
| [59:35](https://www.youtube.com/watch?v=zrT2qETJilw&t=3575s) | **Costo de gradient descent con muchos datos** | Se muestra que calcular el gradiente completo en cada iteración es caro cuando hay cientos de miles de ejemplos, lo que motiva SGD. |
| [1:00:37](https://www.youtube.com/watch?v=zrT2qETJilw&t=3637s) | **SGD: actualizar con un ejemplo por paso** | Se presenta la idea de usar el gradiente de un solo ejemplo en cada paso, la redundancia de los datos y el schedule de step size decreciente. |
| [1:04:21](https://www.youtube.com/watch?v=zrT2qETJilw&t=3861s) | **Implementación de SGD y bug de división** | Se implementa stochastic gradient descent sobre el mismo dataset y se depura en vivo un error por división entera en Python 2. |
| [1:10:12](https://www.youtube.com/watch?v=zrT2qETJilw&t=4212s) | **Comparación de velocidad entre GD y SGD** | Se muestra que SGD converge mucho más rápido en el mismo tiempo y se introducen los mini-batches como punto intermedio. |
| [1:12:15](https://www.youtube.com/watch?v=zrT2qETJilw&t=4335s) | **Zero-one loss no sirve para gradient descent** | Se explica que el gradiente de la zero-one loss es cero casi en todas partes, por lo que los pesos no se actualizan. |
| [1:14:24](https://www.youtube.com/watch?v=zrT2qETJilw&t=4464s) | **Hinge loss y su gradiente** | Se introduce la hinge loss como cota superior convexa de la zero-one loss, se calcula su gradiente por casos y se menciona que la logistic regression es un caso particular del framework. |
| [1:19:39](https://www.youtube.com/watch?v=zrT2qETJilw&t=4779s) | **Resumen de la clase y adelanto de la próxima** | Se resumen score, loss, SGD y se anticipa que la próxima clase verá cómo aprender features y si el objetivo real es optimizar la training loss. |

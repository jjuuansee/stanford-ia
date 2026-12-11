# Artificial Intelligence & Machine Learning 8 - Neural Networks

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 11 de 60 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=pnKXgBHuN58)

## Resumen

La clase introduce las redes neuronales como una forma de construir predictores no lineales mediante descomposición del problema, usando como ejemplo la predicción de colisiones entre dos autos (un problema tipo XOR que un clasificador lineal no puede resolver). Se explican las funciones de activación (logística y ReLU), la representación en capas y la idea de feature learning, y se cierra anticipando cómo aprender los pesos.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** predictor no lineal, problema XOR, descomposición en subproblemas, producto punto y representación vectorial, función threshold y gradiente nulo, función de activación (logística, ReLU), red neuronal de dos capas, red profunda, feature learning, niveles de abstracción, clase de hipótesis, capacidad expresiva de la profundidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pnKXgBHuN58) | **De predictores lineales a redes neuronales** | Se recuerda que los modelos lineales son lineales en el feature vector y en la predicción, y se plantea que las redes neuronales permiten dejar phi(x) fijo y cambiar cómo se combina para predecir. |
| [01:08](https://www.youtube.com/watch?v=pnKXgBHuN58&t=68s) | **Ejemplo motivador: colisión entre dos autos** | Se define el problema con las posiciones x1 y x2 de dos autos, con la regla de que son seguros si están suficientemente separados, y se muestran ejemplos de puntos etiquetados. |
| [03:18](https://www.youtube.com/watch?v=pnKXgBHuN58&t=198s) | **Descomposición en dos subproblemas h1 y h2** | Se parte el problema en dos preguntas, si el auto 1 está a la derecha del auto 2 y viceversa, y la predicción final es segura si al menos una de las dos es verdadera. |
| [05:01](https://www.youtube.com/watch?v=pnKXgBHuN58&t=301s) | **Reescritura vectorial y matricial de la predicción** | Se expresa cada subproblema como producto punto entre un vector de pesos y el feature vector, se apilan en una matriz y se combinan para obtener f(x) en forma matricial. |
| [07:18](https://www.youtube.com/watch?v=pnKXgBHuN58&t=438s) | **Por qué el threshold no sirve: gradientes nulos** | Se muestra que la función escalón tiene gradiente cero casi en todas partes, lo que bloquea gradient descent, y se propone reemplazarla por funciones de activación con gradientes útiles como la logística y la ReLU. |
| [10:28](https://www.youtube.com/watch?v=pnKXgBHuN58&t=628s) | **Definición de la red neuronal de dos capas** | Se describe el cálculo en dos pasos: una matriz de pesos V seguida de una activación sigma para obtener h(x), y luego un producto punto con w para la predicción, y se define la clase de hipótesis correspondiente. |
| [13:08](https://www.youtube.com/watch?v=pnKXgBHuN58&t=788s) | **Generalización a redes profundas** | Se compara el predictor lineal con redes de dos y tres capas, mostrando que se puede iterar la transformación V seguida de sigma tantas veces como se quiera. |
| [14:15](https://www.youtube.com/watch?v=pnKXgBHuN58&t=855s) | **Intuiciones: niveles de abstracción y feature learning** | Se interpreta cada capa como un nivel de abstracción (bordes, partes de objetos, objetos) y la red como un aprendizaje de representaciones sobre las que hace una clasificación lineal. |
| [16:54](https://www.youtube.com/watch?v=pnKXgBHuN58&t=1014s) | **Profundidad: argumentos y cierre del módulo** | Se discute la profundidad como pasos sucesivos de cómputo y su relación con circuitos lógicos, se reconoce que la teoría está abierta, y se resume la idea de descomponer el problema para luego aprender los pesos. |

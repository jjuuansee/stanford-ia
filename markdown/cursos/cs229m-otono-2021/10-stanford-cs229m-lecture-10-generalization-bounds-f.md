# Stanford CS229M - Lecture 10: Generalization bounds for deep nets

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 10 de 20 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=P5-VVI1qLxA)

## Resumen

La clase trata sobre cómo acotar la capacidad de generalización de redes neuronales profundas usando complejidad de Rademacher y covering numbers. Se demuestra un bound que depende del producto de las normas de operador de los pesos, construyendo el cubrimiento capa por capa con un lema de composición Lipschitz. Al final se anticipa que el próximo bound dependerá de la Lipschitzness empírica y no de la cota en el peor caso.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Covering numbers, Complejidad de Rademacher, Norma de operador (norma espectral), Lipschitzness, Composición Lipschitz, Cota de generalización para redes, Cubrimiento multicapa, Desigualdad triangular y telescoping, Desigualdad de Hölder, Desigualdad AM-GM, Activación ReLU y encogimiento de la norma, Flat local minima y SGD

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=P5-VVI1qLxA) | **Repaso de covering numbers y motivación de la clase** | Se recuerda que los covering numbers acotan la complejidad de Rademacher y que la composición con funciones Lipschitz es fácil de controlar, lo que sirve para redes profundas. |
| [02:09](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=129s) | **Setup de la red y teorema de Rademacher con normas** | Se define la red h_theta con r capas y el teorema que acota la complejidad de Rademacher mediante el producto de las normas de operador de los pesos. |
| [05:23](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=323s) | **Interpretación del bound y norma de operador** | Se explica que el término dominante es el producto de las normas espectrales, que equivale a la Lipschitzness del modelo, y se responden preguntas sobre esa norma. |
| [09:12](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=552s) | **Idea general de la prueba por cubrimiento iterativo** | Se plantea que la prueba cubre el conjunto de funciones de forma iterativa, capa por capa, usando Lipschitzness y el lema de composición. |
| [10:49](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=649s) | **Abstracción por capas y cotas de Lipschitz** | Cada capa se trata como una función fi (multiplicación matricial más activación) y se derivan las cotas de Lipschitz y de norma de la salida. |
| [15:17](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=917s) | **Lema para pasar de una capa a varias** | Se enuncia el lema que convierte la cota de covering de cada capa en una cota para la composición de todas, a cambio de un radio adicional. |
| [22:17](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=1337s) | **Construcción iterativa del cover y su tamaño** | Se construye el cubrimiento tomando bolas en cada capa y uniones, y se muestra que el logaritmo del tamaño se suma entre capas. |
| [36:16](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=2176s) | **Prueba del radio del cover con desigualdad triangular** | Con desigualdad triangular y telescoping se acota la distancia entre f y su aproximación, y se explica por qué los epsilon se suman multiplicados por factores de Lipschitz. |
| [49:56](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=2996s) | **Elección de epsilons y cierre del bound de Rademacher** | Se eligen los epsilon_i que balancean el log del tamaño del cover y el radio total, se hace la cuenta algebraica y se pasa a la cota de Rademacher. |
| [1:02:11](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=3731s) | **Hölder y AM-GM para elegir parámetros sin optimizar** | Se usan las desigualdades de Hölder y AM-GM para cancelar los epsilon, y el docente comenta cómo memorizar estas cotas acelera la investigación teórica. |
| [1:14:12](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=4452s) | **Preguntas y transición a un bound mejor** | Se responden preguntas tras la pausa y se anuncia que el siguiente paso es un bound basado en la Lipschitzness real en vez de la cota del peor caso. |
| [1:16:22](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=4582s) | **Límites de la norma de operador y heurística de ReLU** | Con una heurística sobre ReLU, se muestra que las normas de cada capa deben ser mayores que uno, o cerca de raíz de 2, para que la salida no se encoja capa tras capa. |
| [1:19:35](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=4775s) | **Lipschitzness empírica, SGD y flat minima** | Se argumenta que la Lipschitzness sobre los datos de entrenamiento es menor que la del peor caso y que SGD tiende a encontrar mínimos planos, lo que motiva el nuevo bound. |
| [1:21:09](https://www.youtube.com/watch?v=P5-VVI1qLxA&t=4869s) | **Bounds que dependen de datos y anticipo de la próxima clase** | Se justifica que un bound dependa de los datos empíricos porque puede usarse como regularizador, y se anticipa un resultado polinomial que se probará la clase siguiente. |

# Statistical Learning: 10.6 Fitting Neural Networks

**STATS-PY — Statistical Learning with Python** · Clase 77 de 108 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=07zslA8BXZY)

## Resumen

La clase explica cómo ajustar redes neuronales: la suma de cuadrados es un objetivo no convexo, así que se optimiza con gradient descent, y los gradientes se calculan con backpropagation. Después presenta trucos prácticos para mejorar la generalización, como early stopping, stochastic gradient descent, dropout y data augmentation.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Suma de cuadrados, Función no convexa, Gradient descent, Learning rate (rho), Vector gradiente, Backpropagation, Regla de la cadena, Stochastic gradient descent, Mini-batch, Épocas (epochs), Early stopping, Dropout, Data augmentation, Regularización ridge

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=07zslA8BXZY) | **Planteo del ajuste de la red neuronal** | Se define la suma de cuadrados sobre los parámetros w y beta y se advierte que el problema es no convexo. |
| [01:01](https://www.youtube.com/watch?v=07zslA8BXZY&t=61s) | **Gradient descent en una dimensión** | Se explica cómo descender por una función no convexa siguiendo la pendiente hasta llegar a un mínimo local. |
| [03:09](https://www.youtube.com/watch?v=07zslA8BXZY&t=189s) | **Vector gradiente y regla de actualización** | Se define el gradiente en varias dimensiones y la actualización theta menos rho por el gradiente, con rho como learning rate pequeño. |
| [05:19](https://www.youtube.com/watch?v=07zslA8BXZY&t=319s) | **Mínimo global, overfitting y reinicios aleatorios** | Se discute que el mínimo global puede sobreajustar y que conviene promediar soluciones de varios inicios aleatorios. |
| [06:50](https://www.youtube.com/watch?v=07zslA8BXZY&t=410s) | **Backpropagation y regla de la cadena** | Se derivan los gradientes de la suma de cuadrados con la regla de la cadena, propagando el residuo hacia atrás por la red. |
| [10:03](https://www.youtube.com/watch?v=07zslA8BXZY&t=603s) | **Early stopping y aprendizaje lento** | Se presenta early stopping como forma de regularización, aprovechando que gradient descent converge lento, con el ejemplo de IMDb. |
| [11:08](https://www.youtube.com/watch?v=07zslA8BXZY&t=668s) | **Stochastic gradient descent y épocas** | Se reemplaza el gradiente con todos los datos por mini-batches aleatorios y se define época con el ejemplo de MNIST. |
| [12:10](https://www.youtube.com/watch?v=07zslA8BXZY&t=730s) | **Regularización ridge, lasso y dropout** | Se mencionan ridge y lasso para encoger pesos y se explica dropout, que anula unidades al azar en cada paso y se vincula con random forests. |
| [13:45](https://www.youtube.com/watch?v=07zslA8BXZY&t=825s) | **Data augmentation con ruido en datos tabulares** | Se agregan copias perturbadas de cada observación con la misma etiqueta, lo que en mínimos cuadrados equivale a regularización ridge. |
| [15:19](https://www.youtube.com/watch?v=07zslA8BXZY&t=919s) | **Data augmentation en imágenes** | Se aplican transformaciones naturales, como rotar, escalar o cambiar el color, a las imágenes de entrenamiento manteniendo la etiqueta original. |
| [16:23](https://www.youtube.com/watch?v=07zslA8BXZY&t=983s) | **Robustez de la augmentation y hints** | Se argumenta que la augmentation mejora la robustez ante nuevas entradas, idea que ya se conocía como hints. |

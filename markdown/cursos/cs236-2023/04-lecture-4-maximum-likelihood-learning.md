# Lecture 4 - Maximum Likelihood Learning

**CS236 — Deep Generative Models (2023)** · Clase 4 de 18 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=bt3dqcbMLa0)

## Resumen

La clase cierra el tema de modelos autoregresivos: revisa las limitaciones de las RNNs, presenta attention con máscara causal y las convoluciones enmascaradas para generar imágenes. Después plantea el aprendizaje por maximum likelihood, lo conecta con la KL-divergence y la compresión, y termina con Monte Carlo, SGD, overfitting y validación.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Modelos autoregresivos, Estado oculto de RNN, Self-attention con máscara causal, Convoluciones enmascaradas (PixelCNN), KL-divergence, Reverse KL y mode-seeking, Maximum likelihood, Estimación Monte Carlo, SGD con mini-batches, Bias-variance y overfitting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bt3dqcbMLa0) | **Limitaciones de las RNNs como modelo autoregresivo** | Repasa cómo una RNN resume todo el contexto en un único vector oculto, y sus problemas de cuello de botella, unrolling lento y gradientes que explotan o desaparecen. |
| [03:12](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=192s) | **Attention para predecir con todo el contexto** | Introduce attention como forma de comparar query y keys con un producto punto y un softmax, para ponderar qué partes de la secuencia importan. |
| [07:30](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=450s) | **Máscara causal y paralelismo de los transformers** | Explica que hay que enmascarar los tokens futuros para mantener el modelo autoregresivo, y por qué los transformers se entrenan en paralelo mientras las RNNs no. |
| [10:09](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=609s) | **RNNs para generar imágenes píxel a píxel** | Muestra cómo modelar cada píxel con una distribución categórica por canal RGB, con máscaras que respetan el orden, y ejemplos de completado de imágenes en ImageNet reducido. |
| [14:17](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=857s) | **Convoluciones enmascaradas como CNN autoregresiva** | Describe cómo poner ceros en los kernels de convolución para que cada píxel dependa solo de los píxeles anteriores en el orden elegido. |
| [18:27](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=1107s) | **Preguntas sobre orden, transformers en imágenes y eficiencia** | Responde preguntas sobre cuál es el orden correcto de los píxeles, el uso de attention en imágenes, la generación parcial con inpainting y por qué las RNNs son útiles en inferencia. |
| [22:38](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=1358s) | **Blind spot en convoluciones y calidad de muestras** | Explica el blind spot que aparece al apilar convoluciones enmascaradas y cómo se resuelve combinando máscaras, con mejores muestras que una RNN. |
| [24:14](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=1454s) | **Detección de ejemplos adversariales con likelihood** | Muestra que un PixelCNN entrenado asigna probabilidad mucho menor a imágenes adversariales que a las naturales, lo que permite usar la likelihood para detectarlas. |
| [29:35](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=1775s) | **Resumen autoregresivo y planteo del aprendizaje** | Resume ventajas y limitaciones de los modelos autoregresivos y plantea el problema de aprender un modelo a partir de samples i.i.d. de una distribución desconocida. |
| [37:58](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=2278s) | **KL-divergence como medida de similitud entre distribuciones** | Define la KL entre p y q, explica que es asimétrica y no negativa, y la interpreta como la ineficiencia de un esquema de compresión optimizado para la distribución equivocada. |
| [47:05](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=2825s) | **KL inversa y comportamiento mode-seeking** | Compara la KL directa, que obliga a cubrir todo el soporte de los datos, con la KL inversa, que tiende a concentrar la masa de probabilidad en un solo modo. |
| [54:29](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=3269s) | **De la KL a maximum likelihood** | Muestra que minimizar la KL equivale a maximizar el log-likelihood esperado, porque el término de la distribución de datos es una constante que no depende de theta. |
| [59:42](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=3582s) | **Aproximar la esperanza con el promedio sobre el dataset** | Justifica reemplazar la esperanza sobre la distribución de datos por el promedio de log-likelihoods del training set, y discute el riesgo de asignar masa a cosas que no están en los datos. |
| [1:08:15](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=4095s) | **Ejemplo de MLE con monedas y log-likelihood autoregresivo** | Resuelve el ejemplo de Bernoulli en forma cerrada (theta = 0.6) y muestra que, en un autoregresivo, el log-likelihood se descompone en una suma de clasificadores condicionales que se optimizan por gradiente. |
| [1:15:07](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=4507s) | **Gradientes estocásticos con mini-batches** | Explica que el gradiente sobre todo el dataset es muy caro y se aproxima con mini-batches de datos, usando Monte Carlo como en SGD. |
| [1:18:22](https://www.youtube.com/watch?v=bt3dqcbMLa0&t=4702s) | **Overfitting, bias-variance y validación** | Describe el trade-off entre bias y variance al elegir la capacidad del modelo, y propone regularización, parámetros compartidos, cross-validation y validación held-out para detectar overfitting. |

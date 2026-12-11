# Lecture 8 - Normalizing Flows

**CS236 — Deep Generative Models (2023)** · Clase 8 de 18 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=qgTvgBCOyn8)

## Resumen

La clase continúa con los flujos normalizadores: modelos de variable latente con transformaciones invertibles que permiten calcular la verosimilitud exacta con la fórmula de cambio de variable, sin variational inference. Se analizan los requisitos de diseño (invertibilidad y Jacobiano con estructura triangular) y variantes como NICE, RealNVP, MAF e IAF, junto con la destilación de Parallel WaveNet. Cierra con la perspectiva de gaussianization.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Normalizing flows, Fórmula de cambio de variable, Determinante del Jacobiano, Transformaciones invertibles, Verosimilitud exacta, Coupling layers (NICE / RealNVP), Jacobiano triangular, Masked autoregressive flow (MAF), Inverse autoregressive flow (IAF), Destilación teacher-student (Parallel WaveNet), Gaussianization

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qgTvgBCOyn8) | **Repaso de flujos normalizadores y variables latentes** | Se retoma el modelo de variable latente con relación determinista e invertible, que permite evaluar likelihoods exactas sin depender de un encoder. |
| [01:07](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=67s) | **Mapeo invertible y fórmula de cambio de variable** | Se explica cómo calcular la probabilidad de un dato invirtiendo el mapeo, evaluando el prior y corrigiendo con el valor absoluto del determinante del Jacobiano. |
| [04:44](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=284s) | **Composición de capas invertibles y planar flows** | Se muestra que X y Z deben tener la misma dimensión y que apilar capas invertibles da una transformación flexible, ilustrada con planar flows en 2D. |
| [13:43](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=823s) | **Invertibilidad por diseño y costo del determinante** | Se discute que la arquitectura debe ser invertible por construcción y que calcular el determinante de un Jacobiano n×n de forma naive cuesta orden n³. |
| [16:48](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=1008s) | **Entrenamiento por máxima verosimilitud y muestreo** | Se optimizan los parámetros maximizando la log-verosimilitud del dataset, y se explica que el muestreo va del prior al dato y la inferencia de Z se hace invirtiendo el mapeo. |
| [21:36](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=1296s) | **Parametrizar F o su inversa** | Se analizan los trade-offs de parametrizar la dirección de muestreo o la de inferencia, y si las Z de un flow pueden considerarse variables latentes útiles dado que no comprimen. |
| [23:39](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=1419s) | **Requisitos del flow y Jacobiano triangular** | Se fijan los requisitos: prior muestreable, inversas eficientes y Jacobiano triangular, cuyo determinante se obtiene como producto de la diagonal en tiempo lineal. |
| [28:31](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=1711s) | **NICE: coupling aditivo, rescaling y resultados** | Se describe NICE con capas que dejan fijas unas variables y desplazan el resto con una red arbitraria, luego la capa de escalado diagonal, y se muestran muestras en MNIST, SVHN, CIFAR-10 y caras. |
| [39:10](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=2350s) | **RealNVP: traslación y escala por capa** | RealNVP generaliza NICE aplicando traslación y escala elemento a elemento, con un log-determinante igual a la suma de los log-factores de escala. |
| [46:14](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=2774s) | **Resultados de RealNVP e interpolación latente** | Se muestran muestras de mejor calidad en dormitorios y caras, y se ven interpolaciones suaves entre vectores Z obtenidos de imágenes reales. |
| [48:53](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=2933s) | **Modelos autorregresivos continuos como flujos** | Se muestra que un autorregresivo con condicionales gaussianas puede interpretarse como flow, al muestrear mediante transformaciones de ruido normal independiente. |
| [56:53](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=3413s) | **MAF vs IAF: trade-off entre muestreo y verosimilitud** | MAF evalúa verosimilitudes en paralelo pero muestrea de forma secuencial, mientras IAF hace lo opuesto; ambos son el mismo modelo con X y Z intercambiados. |
| [1:05:22](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=3922s) | **Parallel WaveNet: destilación de MAF a IAF** | Se explica cómo entrenar un teacher autorregresivo por máxima verosimilitud y destilar un student IAF minimizando una KL divergence, aprovechando que se puede evaluar la verosimilitud de muestras propias. |
| [1:12:11](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=4331s) | **Límite con datos discretos y preguntas del público** | Se aclara que los flows solo aplican a densidades continuas, por lo que no pueden usarse directamente para modelos de lenguaje con datos discretos. |
| [1:13:48](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=4428s) | **Convoluciones enmascaradas invertibles** | Se muestra cómo usar convoluciones con máscara tipo PixelCNN, incluyendo canales de color, para construir capas invertibles con Jacobiano triangular a costa de un campo receptivo más chico. |
| [1:17:28](https://www.youtube.com/watch?v=qgTvgBCOyn8&t=4648s) | **Gaussianization: CDF, copulas y cierre** | Entrenar un flow equivale a volver los datos cada vez más gaussianos, lo que se ilustra con la CDF de los datos seguida de la inversa de la CDF normal, y se mencionan los copula models como caso de una sola capa. |

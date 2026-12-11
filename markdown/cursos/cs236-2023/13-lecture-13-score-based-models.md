# Lecture 13 - Score Based Models

**CS236 — Deep Generative Models (2023)** · Clase 13 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=8G-OsDs1RLI)

## Resumen

La clase introduce los score-based models, que en vez de modelar la densidad de probabilidad modelan su gradiente logarítmico (el score), lo que evita la constante de normalización. Se explica cómo entrenarlos con score matching y sus versiones escalables (denoising y sliced), y cómo generar muestras con Langevin MCMC, cuyos problemas de mezcla lenta motivan los modelos de difusión de la próxima clase.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** score function (gradiente del log-densidad), normalización de la densidad y función de partición, score matching, Fisher divergence, trace del Jacobiano, denoising score matching, fórmula de Tweedie, sliced score matching, Langevin dynamics (MCMC), manifold hypothesis, mezcla lenta de MCMC en modos separados

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8G-OsDs1RLI) | **Panorama de modelos generativos y motivación del enfoque** | Se repasan los modelos basados en verosimilitud (autoregresivos, flujos, VAE, EBMs) y los implícitos (GANs), con sus limitaciones de normalización e inestabilidad de entrenamiento, y se presenta la idea de modelar el score. |
| [03:19](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=199s) | **El score como gradiente del log-densidad** | Se define el score como el gradiente respecto de x del log de la densidad, se interpreta como un campo vectorial y se explica por qué no requiere normalización. |
| [07:29](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=449s) | **Score matching: de EBMs a familias generales** | Se muestra cómo la Fisher divergence permite entrenar EBMs sin calcular la función de partición y por qué el objetivo sirve para cualquier familia que permita calcular el gradiente respecto de x. |
| [12:12](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=732s) | **Modelar directamente el campo vectorial de scores** | La red neuronal pasa a ser una función vectorial que estima el score, sin necesidad de que sea gradiente de un escalar, y se plantea el objetivo de ajustarla a la densidad de los datos a partir de muestras. |
| [15:58](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=958s) | **Preguntas sobre zonas de baja densidad y overfitting** | La clase discute si el modelo puede aprender el score en regiones sin datos entre clusters, el riesgo de overfitting y la relación entre aprender el score y aprender la verosimilitud. |
| [22:53](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=1373s) | **Fisher divergence e integración por partes** | Se formaliza el problema de comparar campos vectoriales con la Fisher divergence y se usa integración por partes para reescribir el objetivo sin depender de la densidad real, quedando un término con el trace del Jacobiano. |
| [31:24](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=1884s) | **Denoising score matching: suavizar con ruido gaussiano** | Se propone estimar el score de la densidad de datos con ruido agregado, lo que elimina el costoso trace del Jacobiano, y se deriva el objetivo mediante la expansión del cuadrado y el truco del gradiente del log. |
| [43:39](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=2619s) | **Objetivo denoising e interpretación como eliminación de ruido** | El objetivo se reduce a una pérdida L2 donde la red predice el ruido agregado a cada dato, y se discute que el estimador aprende el score de la densidad suavizada aunque no del dato limpio. |
| [55:10](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=3310s) | **Fórmula de Tweedie y denoising óptimo** | Se explica que el mejor denoiser sigue el gradiente de la log-densidad con ruido, con ejemplos de tres imágenes y de si la elección del ruido gaussiano es necesaria para la equivalencia. |
| [59:24](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=3564s) | **Sliced score matching con proyecciones aleatorias** | Se comparan los campos vectoriales proyectados sobre direcciones aleatorias, lo que se calcula con un solo backpropagation mediante productos Jacobiano-vector, y se discuten la varianza y los resultados experimentales. |
| [1:08:55](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=4135s) | **Muestreo con gradient ascent y Langevin MCMC** | Con el score estimado se generan muestras partiendo de ruido y siguiendo el campo vectorial, primero con gradient ascent y luego agregando ruido gaussiano en cada paso (Langevin MCMC), que converge a la densidad en el límite. |
| [1:13:40](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=4420s) | **Fallas de Langevin: manifolds y densidades bajas** | El muestreo ingenuo no da buenas muestras con MNIST, CelebA o CIFAR-10 porque los datos viven en manifolds donde el score no está bien definido y el modelo estima mal el score lejos de los datos de entrenamiento. |
| [1:18:56](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=4736s) | **Mezcla lenta de Langevin con modos separados** | Cuando la densidad es mezcla de soportes disjuntos, el score no depende de los pesos de la mezcla, así que Langevin no reproduce las proporciones correctas; esto motiva los modelos de difusión de la próxima clase. |

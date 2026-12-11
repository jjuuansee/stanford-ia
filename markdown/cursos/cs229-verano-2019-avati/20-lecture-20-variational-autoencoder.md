# Lecture 20 - Variational Autoencoder

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 20 de 23 · 1 h 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=-TPFg-RG-KY)

## Resumen

La clase de CS229 (Stanford, verano 2019) presenta los variational autoencoders como uno de los modelos generativos profundos más simples. Repasa autoencoders, EM con muestreo MCMC, variational inference y variational EM, y muestra cómo el reparameterization trick permite entrenar el VAE por gradiente. Antes, recapitula maximum entropy, calibración y proper scoring rules.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Variational autoencoder (VAE), Autoencoder con bottleneck, Encoder y decoder, Expectation maximization (EM), MCMC EM y muestreo de Gibbs, Variational inference, ELBO, Mean-field assumption, Amortized inference, Reparameterization trick, Coordinate ascent vs. gradient descent, Maximum entropy y calibración

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=5s) | **Introducción al VAE y plan de la clase** | Se presentan los deep generative models y el VAE como punto de partida, y se describe la secuencia de temas del día. |
| [02:16](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=136s) | **Logística del final y última clase matemática** | Se explica que el final es acumulativo, que esta es la última clase muy matemática y que la semana siguiente será de repaso. |
| [02:48](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=168s) | **Repaso de maximum entropy y familia exponencial** | Se recuerda que maximizar la entropía con restricciones de momentos lleva a la familia exponencial, equivalente a maximum likelihood. |
| [08:35](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=515s) | **Calibración y proper scoring rules** | Se define la calibración como coincidencia entre probabilidades predichas y frecuencias observadas, y se explica qué es una regla de scoring propia. |
| [11:47](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=707s) | **Autoencoders: encoder, decoder y bottleneck** | Se describe la red que comprime x en un z de menor dimensión y lo reconstruye, entrenada por reconstrucción sin etiquetas y con backpropagation. |
| [20:32](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=1232s) | **Autoencoders frente a PCA y denoising** | Se compara el autoencoder con PCA, señalando que la transformación puede ser no lineal, y se mencionan los denoising autoencoders. |
| [26:21](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=1581s) | **Repaso de EM y MCMC EM** | Se recuerdan los pasos E y M y se muestra cómo estimar el paso M con Monte Carlo cuando el posterior no tiene forma cerrada. |
| [39:30](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=2370s) | **Variational inference como alternativa al muestreo** | Se presentan tres opciones para el posterior y se muestra que la diferencia entre log P(x) y el ELBO es una divergencia KL(Q \|\| P(z\|x)). |
| [46:27](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=2787s) | **Trade-offs entre muestreo y optimización** | Se comparan Monte Carlo y variational inference en convergencia, calidad de la aproximación y criterio de parada, y se introduce variational EM. |
| [52:31](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=3151s) | **Mean-field assumption y burn-in en MCMC** | Se explica la factorización independiente de Q llamada mean-field y se comenta la dificultad de detectar el fin del burn-in en MCMC. |
| [57:22](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=3442s) | **Coordinate ascent y paso a gradient descent** | Se describe EM como coordinate ascent sobre el ELBO y se propone maximizar el ELBO completo por gradiente. |
| [1:01:04](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=3664s) | **Modelo generativo del VAE: prior y likelihood** | Se define z con prior gaussiano estándar y x dado z como gaussiana con media dada por una red g parametrizada por theta. |
| [1:04:17](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=3857s) | **Amortized inference con redes para media y varianza** | Se usa una red q(x; phi) y otra v(x; psi) para producir la media y la varianza diagonal de Q para cada ejemplo, compartiendo parámetros entre ejemplos. |
| [1:21:16](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=4876s) | **ELBO amortizado y reglas de actualización** | Se escribe el ELBO en función de phi, psi y theta y se plantean las actualizaciones por gradiente hasta convergencia, con SGD. |
| [1:28:02](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=5282s) | **Gradiente respecto a theta del decoder** | Se muestra que el gradiente respecto a theta se obtiene metiendo el gradiente dentro de la esperanza, y que equivale a la log-verosimilitud del decoder. |
| [1:31:21](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=5481s) | **Reparameterization trick para gradientes de phi** | Como la esperanza depende de phi, se reescribe z = mu + sigma * epsilon con epsilon estándar para poder pasar el gradiente dentro de la esperanza. |
| [1:38:50](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=5930s) | **Estimación Monte Carlo del gradiente y arquitectura completa** | Se aproxima la esperanza restante con una muestra de z, que pasa por el decoder, y se arma la red completa encoder-decoder con el ELBO como objetivo. |
| [1:48:53](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=6533s) | **VAE como alternativa a EM y no convexidad** | Se aclara que el VAE no es EM sino una alternativa que cambia coordinate ascent por gradient descent, y que tiene óptimos locales. |
| [1:49:57](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=6597s) | **Pérdida del VAE y relación con el autoencoder** | Con varianza constante la pérdida se reduce al error cuadrático, y el VAE se parece a un autoencoder con ruido agregado en la capa z. |
| [1:51:33](https://www.youtube.com/watch?v=-TPFg-RG-KY&t=6693s) | **Cierre y próximas clases** | Se cierra el bloque de aprendizaje no supervisado y se anuncia que el viernes habrá métricas de evaluación y consejos prácticos, y el lunes el repaso para el final. |

# Lecture 16 - Score Based Diffusion Models

**CS236 — Deep Generative Models (2023)** · Clase 16 de 18 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=VsllsC2JMGY)

## Resumen

La clase retoma los modelos de difusión y los interpreta como un VAE jerárquico con encoder fijo, donde el encoder agrega ruido gaussiano y el decoder se aprende estimando el score. Después muestra cómo el proceso se convierte en una SDE y luego en una ODE determinista, lo que permite calcular likelihoods exactas como en un flujo normalizante.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** score function, denoising score matching, Langevin dynamics, annealed Langevin dynamics, VAE jerárquico, ELBO, proceso de difusión gaussiano, marginales gaussianas en forma cerrada, DDPM, SDE inversa, Euler-Maruyama y predictor-corrector, DDIM y ODE determinista, flujo normalizante y likelihood exacta

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VsllsC2JMGY) | **Introducción y repaso de score-based models** | Se presentan los temas de la clase y se recuerda cómo modelar una distribución con el score y estimarlo con score matching. |
| [03:10](https://www.youtube.com/watch?v=VsllsC2JMGY&t=190s) | **Denoising score matching y annealed Langevin dynamics** | Se explica por qué estimar el score de datos con ruido gaussiano es más eficiente, y cómo usar varios niveles de ruido para generar muestras con Langevin. |
| [09:27](https://www.youtube.com/watch?v=VsllsC2JMGY&t=567s) | **Proceso de ruido como encoder de un VAE** | Se interpreta el paso de datos a ruido como un encoder fijo de un VAE jerárquico, donde cada paso agrega un poco de ruido gaussiano. |
| [16:59](https://www.youtube.com/watch?v=VsllsC2JMGY&t=1019s) | **Marginales gaussianas y analogía con difusión física** | Se muestra que las marginales se calculan en forma cerrada, lo que permite simular saltos directos, y se explica por qué se llama difusión. |
| [22:15](https://www.youtube.com/watch?v=VsllsC2JMGY&t=1335s) | **Invertir el proceso con un decoder variacional** | Se plantea generar desde ruido puro usando un prior gaussiano y conditionals aprendidos por una red neuronal, ya que la inversa real es desconocida. |
| [29:09](https://www.youtube.com/watch?v=VsllsC2JMGY&t=1749s) | **Analogía con VAE jerárquico y encoder fijo** | Se compara el modelo de difusión con un VAE jerárquico, notando que aquí el encoder no se aprende y solo se agrega ruido. |
| [36:32](https://www.youtube.com/watch?v=VsllsC2JMGY&t=2192s) | **ELBO de la difusión y equivalencia con DDPM** | Se deriva el ELBO con encoder fijo y se muestra que, con una parametrización por predicción de ruido, su pérdida es equivalente a denoising score matching. |
| [45:04](https://www.youtube.com/watch?v=VsllsC2JMGY&t=2704s) | **Pesos del ELBO y límites de generalización** | Se discuten los pesos lambda que en la práctica se fijan en 1, por qué no optimizan estrictamente el ELBO y que el modelo solo generaliza dentro de la distribución de entrenamiento. |
| [49:22](https://www.youtube.com/watch?v=VsllsC2JMGY&t=2962s) | **Entrenamiento con t aleatorio y modelo amortizado** | Se explica que en cada paso de entrenamiento se muestrea un t al azar y una sola red sirve para todos los niveles de ruido, lo que hace eficiente el entrenamiento. |
| [51:58](https://www.youtube.com/watch?v=VsllsC2JMGY&t=3118s) | **U-Net, noise schedules y encoders aprendidos** | Se describe la arquitectura U-Net usada para predecir ruido, las distintas elecciones de noise schedule y las dificultades de aprender el encoder. |
| [55:15](https://www.youtube.com/watch?v=VsllsC2JMGY&t=3315s) | **Límite continuo: de pasos discretos a tiempo continuo** | Se toma el límite de infinitos pasos finos para pasar de la difusión discreta a un proceso continuo descrito por una SDE. |
| [1:00:00](https://www.youtube.com/watch?v=VsllsC2JMGY&t=3600s) | **SDE inversa y estimación del score en continuo** | Se muestra que la SDE inversa depende solo del score, que se aproxima con una red que recibe x y t y se entrena con denoising score matching. |
| [1:03:12](https://www.youtube.com/watch?v=VsllsC2JMGY&t=3792s) | **Resolver la SDE: Euler-Maruyama y predictor-corrector** | Se explica cómo discretizar numéricamente la SDE inversa, que DDPM corresponde a un predictor y que Langevin puede actuar como corrector. |
| [1:06:23](https://www.youtube.com/watch?v=VsllsC2JMGY&t=3983s) | **DDIM: convertir la SDE en una ODE determinista** | Se presenta DDIM como una ODE con las mismas marginales que la SDE original, sin ruido en cada paso, lo que la vuelve más eficiente. |
| [1:08:28](https://www.youtube.com/watch?v=VsllsC2JMGY&t=4108s) | **Flujo normalizante y likelihoods exactas** | Se muestra que la ODE define un mapeo invertible, convirtiendo el modelo en un flujo que permite calcular la likelihood exacta con la fórmula de cambio de variables. |

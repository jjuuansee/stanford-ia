# Lecture 11 - Energy Based Models

**CS236 — Deep Generative Models (2023)** · Clase 11 de 18 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=m61KiAMCJ5Q)

## Resumen

Clase de Stanford CS236 sobre modelos basados en energía (energy-based models, EBMs). Explica por qué los EBMs ofrecen máxima flexibilidad en la arquitectura al no requerir normalización por diseño, a costa de una función de partición intratable, y cómo entrenarlos con contrastive divergence y muestrear con MCMC.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Energy-based models (EBM), Función de partición (partition function), Normalización de densidades, Exponencial de f_theta como energía, Máxima verosimilitud intractable, Contrastive divergence, MCMC (Markov chain Monte Carlo), Product of experts, Restricted Boltzmann Machine (RBM), Comparación sin función de partición, Maldición de la dimensionalidad, GAN vs. likelihood

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=m61KiAMCJ5Q) | **Repaso del diseño de modelos generativos** | Se recuerda el esquema general: datos, familia de modelos y función de pérdida, y las limitaciones de los modelos con likelihood y de las GAN. |
| [03:14](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=194s) | **Limitaciones de GAN y motivación de los EBM** | Se explican los problemas de entrenamiento adversarial (minimax inestable, mode collapse) y se presenta el EBM como alternativa más flexible y estable. |
| [06:58](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=418s) | **Restricciones para definir densidades válidas** | Se explica que una densidad debe ser no negativa y normalizada, y que la normalización es la restricción difícil de garantizar con redes neuronales arbitrarias. |
| [15:33](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=933s) | **Definición de EBM con función de partición** | Se define p(x) = exp(f_theta(x)) / Z_theta, mostrando que dividir por la integral normaliza cualquier función no negativa, y se justifica el uso de la exponencial. |
| [19:19](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=1159s) | **Familias con normalización analítica y exponencial** | Se ven ejemplos cerrados (Gaussiana, exponencial, familia exponencial) donde la constante de normalización se calcula analíticamente, y cómo se construyen mezclas y modelos autorregresivos normalizados por diseño. |
| [28:59](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=1739s) | **Costos de flexibilidad: muestreo y evaluación** | Se discute por qué los EBM son difíciles de muestrear y evaluar, y cómo la maldición de la dimensionalidad vuelve intratable la función de partición. |
| [47:06](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=2826s) | **Comparaciones, denoising y composición de modelos** | Se muestra que comparar probabilidades no requiere la función de partición (útil en denoising y clasificación) y cómo combinar expertos con producto de modelos. |
| [52:21](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=3141s) | **Restricted Boltzmann Machines y deep Boltzmann machines** | Se presenta la RBM como EBM con variables latentes binarias, su energía cuadrática y su uso histórico para preentrenar redes profundas. |
| [1:03:27](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=3807s) | **Por qué el entrenamiento por máxima verosimilitud es difícil** | Se explica que calcular la función de partición y su gradiente es exponencialmente costoso, lo que hace inviable el entrenamiento directo por likelihood. |
| [1:07:33](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=4053s) | **Contrastive divergence y gradiente de la log-verosimilitud** | Se deriva el gradiente de la log-verosimilitud como diferencia de gradientes entre datos y muestras del modelo, aproximada con Monte Carlo en el algoritmo de contrastive divergence. |
| [1:18:40](https://www.youtube.com/watch?v=m61KiAMCJ5Q&t=4720s) | **Muestreo con MCMC y aceptación de movimientos** | Se describe un método MCMC de búsqueda local que acepta siempre los movimientos que suben la probabilidad y, a veces, los que la bajan, para explorar el espacio y obtener muestras reales. |

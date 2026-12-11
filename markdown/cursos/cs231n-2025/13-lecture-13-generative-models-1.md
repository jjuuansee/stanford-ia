# Lecture 13: Generative Models 1

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 13 de 18 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=zbHXQRUNlH0)

## Resumen

Clase 13 de CS231N que cierra el tema de self-supervised learning (contrastive learning con SimCLR, MoCo y DINO) y arranca con modelos generativos. Explica la diferencia entre aprendizaje supervisado y no supervisado, y entre modelos discriminativos, generativos y generativos condicionales. Luego presenta una taxonomía de modelos generativos y desarrolla dos de ellos: los modelos autorregresivos y los variational autoencoders (VAE) con su ELBO.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** self-supervised learning, contrastive learning, SimCLR, MoCo, DINO v2, modelo discriminativo vs generativo, modelo generativo condicional, maximum likelihood estimation, modelos autorregresivos, autoencoder, variational autoencoder (VAE), ELBO, reparameterization trick

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zbHXQRUNlH0) | **Repaso de self-supervised learning y pretext tasks** | Se recuerda el esquema encoder-decoder con tareas pretexto (rotación, rearrangement, reconstrucción) y la transferencia a tareas downstream con pocas labels. |
| [02:40](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=160s) | **Contrastive learning: SimCLR** | Se explica cómo SimCLR acerca augmentations de la misma imagen y aleja las de imágenes distintas, con la limitación de requerir batches muy grandes. |
| [05:50](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=350s) | **MoCo y DINO / DINO v2** | MoCo usa una cola de batches previos y un momentum encoder (promedio móvil exponencial de pesos), y DINO v2 escala este enfoque a 142 millones de imágenes. |
| [10:32](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=632s) | **Introducción a los modelos generativos** | Se destaca cómo estos modelos pasaron de no funcionar a ser muy efectivos gracias a más cómputo, datos y recetas de entrenamiento estables. |
| [12:08](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=728s) | **Aprendizaje supervisado vs no supervisado** | Se comparan ambos paradigmas con ejemplos como clasificación, detección, clustering, PCA y estimación de densidad. |
| [15:13](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=913s) | **Modelos discriminativos, generativos y condicionales** | Se analiza qué compite por masa de probabilidad en cada tipo de modelo y cómo se relacionan entre sí vía la regla de Bayes. |
| [23:25](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=1405s) | **Usos de cada tipo de modelo generativo** | Se discute para qué sirve cada modelo y por qué los condicionales son los más útiles cuando hay ambigüedad en la salida (lenguaje, texto a imagen, imagen a video). |
| [30:12](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=1812s) | **Taxonomía de modelos generativos** | Se presenta el árbol de densidad explícita vs implícita, con autorregresivos, VAE, GAN y difusión como las cuatro hojas. |
| [34:52](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=2092s) | **Maximum likelihood y modelos autorregresivos** | Se plantea el objetivo de maximum likelihood, la descomposición por regla de la cadena y su implementación con RNNs y transformers enmascarados. |
| [42:09](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=2529s) | **Autorregresivos aplicados a imágenes** | Se muestra cómo tratar una imagen como secuencia de valores de pixel y por qué es carísimo a alta resolución. |
| [45:18](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=2718s) | **Autoencoders y motivación del VAE** | Se introducen los autoencoders con bottleneck y la idea de imponer una distribución conocida sobre el espacio latente para poder samplear. |
| [53:39](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=3219s) | **Formulación probabilística del VAE** | Se plantea el modelo de variable latente z, la intractabilidad de la integral y de la posterior, y la solución de agregar un encoder q aproximado. |
| [58:48](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=3528s) | **Encoder y decoder como distribuciones gaussianas** | Se detalla cómo las redes producen media y varianza diagonal, y por qué con varianza fija la loss equivale a L2. |
| [1:02:59](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=3779s) | **Derivación del ELBO** | Se deduce el lower bound sobre log p(x) con un término de reconstrucción, un término KL contra el prior y un KL intratable que se descarta. |
| [1:09:13](https://www.youtube.com/watch?v=zbHXQRUNlH0&t=4153s) | **Entrenamiento del VAE, sampling y cierre** | Se explica el reparameterization trick, la tensión entre reconstrucción y prior, el sampling desde el prior y un recap con adelanto de GAN y difusión. |

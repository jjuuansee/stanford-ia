# Lecture 12: Self-Supervised Learning

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 12 de 18 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=4howBU7THbM)

## Resumen

Clase de Stanford CS231N sobre self-supervised learning en visión por computadora. Se explica cómo entrenar encoders sin etiquetas manuales mediante pretext tasks (rotación, jigsaw, inpainting, colorización, masked autoencoders) y se introduce contrastive learning con la loss InfoNCE y frameworks como SimCLR y MoCo.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** Self-supervised learning, Pretext task, Downstream task, Linear probing, Predicción de rotación, Jigsaw puzzle, Inpainting, Colorización, Masked autoencoders (MAE), Contrastive learning, InfoNCE loss, SimCLR y MoCo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4howBU7THbM) | **Repaso y motivación: el costo de las etiquetas** | Se repasan las clases anteriores y se plantea que las features de las redes son buenas representaciones, pero entrenarlas a escala requiere muchísimo etiquetado manual. |
| [04:29](https://www.youtube.com/watch?v=4howBU7THbM&t=269s) | **Idea general de self-supervised learning** | Se define el esquema pretext task más downstream task: se entrena un encoder sin etiquetas y luego se transfiere agregando una capa liviana para la tarea de interés. |
| [08:37](https://www.youtube.com/watch?v=4howBU7THbM&t=517s) | **Ejemplos de pretext tasks y cómo evaluarlas** | Se presentan rotación, jigsaw, completar imágenes y colorización, y se discute cómo evaluar con la calidad de representaciones, t-SNE y el rendimiento en la tarea downstream. |
| [12:21](https://www.youtube.com/watch?v=4howBU7THbM&t=741s) | **Self-supervised en LLMs, robótica y agenda** | Se muestra el pipeline de rotación con capas FC y se remarca que el mismo paradigma sustenta a los LLMs, el habla y la robótica, antes de pasar a la agenda de la clase. |
| [15:36](https://www.youtube.com/watch?v=4howBU7THbM&t=936s) | **Predicción de rotaciones y resultados** | Se explica la tarea de clasificar cuatro ángulos de rotación y se muestran resultados en CIFAR10 y PASCAL VOC frente a inicialización aleatoria y pre-training supervisado. |
| [21:33](https://www.youtube.com/watch?v=4howBU7THbM&t=1293s) | **Atención de los modelos y patches con jigsaw** | Se comparan los mapas de atención de modelos supervisados y self-supervised, y se pasa a predecir la posición de patches y a resolver jigsaw con 64 permutaciones. |
| [26:30](https://www.youtube.com/watch?v=4howBU7THbM&t=1590s) | **Inpainting con reconstruction loss** | Se describe la tarea de reconstruir regiones enmascaradas con un encoder-decoder, calculando la loss solo sobre el área enmascarada y sumando una loss adversarial. |
| [31:24](https://www.youtube.com/watch?v=4howBU7THbM&t=1884s) | **Colorización y split-brain autoencoder** | Se explica predecir los canales A y B del espacio LAB a partir de la luminosidad, y su generalización al split-brain autoencoder y a datos RGB-D. |
| [36:15](https://www.youtube.com/watch?v=4howBU7THbM&t=2175s) | **Colorización de video y tracking** | Se muestra cómo colorizar video usando un frame de referencia y attention entre píxeles, lo que permite aprender a trackear objetos sin etiquetas. |
| [41:03](https://www.youtube.com/watch?v=4howBU7THbM&t=2463s) | **Preguntas sobre encoder, decoder y permutaciones** | Se responden dudas sobre cómo se entrena el encoder con las labels del pretext task, la relación entre encoder y decoder y la elección de 64 permutaciones. |
| [45:47](https://www.youtube.com/watch?v=4howBU7THbM&t=2747s) | **Masked Autoencoders (MAE)** | Se detalla MAE: un ViT encoder que ve solo el 25% de los patches, mask tokens compartidos, un decoder y loss MSE sobre los patches enmascarados. |
| [51:16](https://www.youtube.com/watch?v=4howBU7THbM&t=3076s) | **Linear probing, fine-tuning y ablaciones de MAE** | Se distingue linear probing de full fine-tuning y se revisan ablaciones como el masking ratio de 75% y el muestreo aleatorio, con MAE superando a Dino y MoCo v3. |
| [54:28](https://www.youtube.com/watch?v=4howBU7THbM&t=3268s) | **Límites de las pretext tasks y preguntas** | Se resume que cada pretext task aprende features poco generales y se responden preguntas sobre split-brain y sobre cómo los tokens llegan al decoder en MAE. |
| [58:12](https://www.youtube.com/watch?v=4howBU7THbM&t=3492s) | **Contrastive learning y loss InfoNCE** | Se plantea atraer muestras positivas y repeler negativas, se formula la loss InfoNCE como cross entropy sobre scores y se la vincula con una cota inferior de la información mutua. |
| [1:05:43](https://www.youtube.com/watch?v=4howBU7THbM&t=3943s) | **SimCLR y decisiones de diseño** | Se describe SimCLR con dos augmentations por imagen, la projection head y la necesidad de batches grandes, con resultados cercanos al aprendizaje supervisado. |
| [1:11:13](https://www.youtube.com/watch?v=4howBU7THbM&t=4273s) | **MoCo, CPC y DINO** | Se presenta MoCo con su cola de negativos y su momentum encoder, la mejora de MoCo v2 y se menciona CPC, MoCo v3 y DINO con arquitectura student-teacher. |

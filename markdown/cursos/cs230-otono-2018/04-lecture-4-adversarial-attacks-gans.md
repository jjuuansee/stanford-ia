# Lecture 4 - Adversarial Attacks / GANs

**CS230 — Deep Learning (Otoño 2018)** · Clase 4 de 10 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=ANszao6YQuM)

## Resumen

La clase cubre dos temas de Stanford CS230: los ejemplos adversarios, que son imágenes modificadas de forma casi imperceptible para engañar a una red clasificadora, y las Generative Adversarial Networks (GANs), que entrenan un generador y un discriminador en un juego minimax. Se explican los ataques y defensas, la intuición lineal de por qué existen los adversarios, y cómo entrenar y evaluar GANs, con ejemplos como CycleGAN.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Ejemplos adversarios, Optimización de la imagen por gradiente con red fija, Fast Gradient Sign Method (FGSM), Ataques dirigidos vs no dirigidos, White-box vs black-box, Transferibilidad de adversarios, Adversarial training, Hipótesis de linealidad (Goodfellow), GAN: generador y discriminador, Juego minimax, Costo no saturante del generador, CycleGAN y pérdida de consistencia cíclica, Inception score

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ANszao6YQuM) | **Introducción y temario de la clase** | Se presentan los dos temas del día, ejemplos adversarios y GANs, y se aclara que parte del contenido depende de los videos de BatchNorm. |
| [01:38](https://www.youtube.com/watch?v=ANszao6YQuM&t=98s) | **Ejemplos adversarios: el ataque como optimización** | Se explica el hallazgo de Szegedy et al. sobre los puntos ciegos de las redes y se plantea encontrar una imagen que el clasificador preentrenado reconozca como iguana. |
| [07:56](https://www.youtube.com/watch?v=ANszao6YQuM&t=476s) | **Por qué las imágenes adversarias no parecen iguanas** | Se compara el tamaño del espacio de imágenes posibles con el de imágenes reales y se muestra que la optimización sin restricciones suele caer fuera de la distribución real. |
| [10:33](https://www.youtube.com/watch?v=ANszao6YQuM&t=633s) | **Ataques restringidos: gato clasificado como iguana** | Se agrega una restricción para que la imagen siga pareciendo gato, se discuten usos maliciosos como evadir detectores y se muestra un ejemplo real con un teléfono. |
| [19:04](https://www.youtube.com/watch?v=ANszao6YQuM&t=1144s) | **Ataques dirigidos, white-box, black-box y transferibilidad** | Se distinguen ataques dirigidos de no dirigidos, según si el atacante tiene acceso a los parámetros, y se explica por qué los adversarios se transfieren entre modelos. |
| [22:11](https://www.youtube.com/watch?v=ANszao6YQuM&t=1331s) | **Defensas: safety net, ensembles y entrenamiento adversarial** | Se presentan defensas como un filtro previo tipo safety net, el uso de ensembles y el entrenamiento con ejemplos adversarios, junto con sus costos y limitaciones. |
| [25:53](https://www.youtube.com/watch?v=ANszao6YQuM&t=1553s) | **Hipótesis de linealidad y ejemplo con regresión lineal** | Se argumenta que la linealidad de las redes, y no el sobreajuste, explica los adversarios, y se muestra con un ejemplo numérico de regresión lineal cómo una perturbación pequeña cambia mucho la salida. |
| [40:33](https://www.youtube.com/watch?v=ANszao6YQuM&t=2433s) | **Fast Gradient Sign Method y efecto de la dimensionalidad** | Se deriva el método FGSM a partir del signo del gradiente y se explica por qué en imágenes de alta dimensión pequeños cambios por píxel alcanzan para alterar la salida. |
| [43:09](https://www.youtube.com/watch?v=ANszao6YQuM&t=2589s) | **Gradientes altos y linealidad en redes no lineales** | Se argumenta con la regla de la cadena que las redes con gradientes altos y comportamiento lineal, como las que usan ReLU, son más vulnerables a los adversarios. |
| [45:55](https://www.youtube.com/watch?v=ANszao6YQuM&t=2755s) | **Motivación de las GANs y distribuciones de datos** | Se plantea la idea de modelos generativos que capturen la distribución de imágenes reales, con menos parámetros que datos, para generar imágenes nuevas. |
| [49:04](https://www.youtube.com/watch?v=ANszao6YQuM&t=2944s) | **Juego minimax entre generador y discriminador** | Se describe el entrenamiento adversarial donde el discriminador distingue real de generado y el generador intenta engañarlo, usando minibatches separados. |
| [53:51](https://www.youtube.com/watch?v=ANszao6YQuM&t=3231s) | **Función de costo del discriminador y del generador** | Se derivan los costos a partir de la binary cross-entropy: el discriminador acierta en reales y falsos, y el generador busca que sus muestras sean clasificadas como reales. |
| [56:33](https://www.youtube.com/watch?v=ANszao6YQuM&t=3393s) | **Costo no saturante y trucos de entrenamiento** | Se muestra por qué el costo minimax satura al inicio y se reemplaza por el costo no saturante, junto con entrenar más el discriminador y otros trucos para estabilizar. |
| [1:07:06](https://www.youtube.com/watch?v=ANszao6YQuM&t=4026s) | **Resultados: aritmética latente, StackGAN y traducción de imágenes** | Se muestran resultados llamativos como operaciones lineales sobre el código latente que generan rostros, ejemplos de StackGAN y generación de imágenes satelitales a partir de mapas. |
| [1:09:46](https://www.youtube.com/watch?v=ANszao6YQuM&t=4186s) | **CycleGAN: traducción horse-zebra sin pares** | Se diseña una traducción entre caballos y cebras con datos no pareados, usando dos generadores, dos discriminadores y una pérdida de consistencia cíclica. |
| [1:16:01](https://www.youtube.com/watch?v=ANszao6YQuM&t=4561s) | **Demos y aplicaciones: ramen, bordes a gatos y super-resolución** | Se muestran demos divertidas como convertir ramen en caras y generar gatos a partir de bordes, y aplicaciones en super-resolución, privacidad médica y manufactura dental. |
| [1:20:13](https://www.youtube.com/watch?v=ANszao6YQuM&t=4813s) | **Evaluación de GANs: anotación humana e Inception score** | Se comparan la evaluación con anotadores humanos y métricas automáticas basadas en Inception, como el Inception score y la Fréchet Inception Distance. |
| [1:22:23](https://www.youtube.com/watch?v=ANszao6YQuM&t=4943s) | **Logística: quizzes, asignación y proyecto** | Se anuncian los quizzes de C3M1 y C3M2, la programming assignment y la entrega de propuestas de proyecto con los TAs. |

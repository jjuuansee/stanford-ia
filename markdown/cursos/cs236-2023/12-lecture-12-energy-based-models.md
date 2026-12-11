# Lecture 12 - Energy Based Models

**CS236 — Deep Generative Models (2023)** · Clase 12 de 18 · 1 h 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=Nci1Bepcy0g)

## Resumen

La clase retoma los energy-based models (EBMs) y explica por qué entrenarlos por máxima verosimilitud es difícil: la función de partición es intratable y hay que muestrear en cada paso. Después presenta alternativas que evitan el muestreo durante el entrenamiento, como score matching, Fisher divergence y noise contrastive estimation, además de repasar MCMC y Langevin dynamics para generar muestras.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Energy-based models (EBMs), Función de partición (normalización intratable), Contrastive divergence, MCMC y detailed balance, Langevin dynamics, Score function (gradiente del log-likelihood respecto de x), Fisher divergence, Integración por partes en score matching, Traza del Hessiano, Noise contrastive estimation (NCE), Z como parámetro aprendible, Flow contrastive estimation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Nci1Bepcy0g) | **Recap de EBMs y función de partición intractable** | Se repasa la definición de un EBM con energía f theta, por qué Z theta es intratable y qué sí se puede comparar entre dos datos. |
| [02:13](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=133s) | **Máxima verosimilitud y contrastive divergence** | Se explica por qué el gradiente del log-likelihood necesita muestras del modelo y cómo contrastive divergence aproxima ese gradiente contrastando datos reales contra muestras falsas. |
| [08:38](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=518s) | **MCMC y detailed balance para muestrear EBMs** | Se describe el muestreo con cadenas de Markov tipo Metropolis, con aceptación de movimientos hacia arriba y hacia abajo, y por qué detailed balance garantiza que p theta sea punto fijo. |
| [14:59](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=899s) | **Costo del muestreo y transición hacia Langevin** | Se explica que MCMC necesita muchos pasos para dar muestras buenas, lo que lo hace inviable dentro del loop de entrenamiento de contrastive divergence. |
| [19:08](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=1148s) | **Langevin dynamics: ruido, step size y versión ajustada** | Se define el paso de gradient ascent con ruido gaussiano, el balance entre señal y ruido según el step size, y la diferencia entre la versión ajustada con accept/reject y la no ajustada. |
| [22:19](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=1339s) | **Gradiente en x y costo del muestreo en entrenamiento** | Se muestra que el gradiente respecto de x no depende de Z, lo que vuelve eficiente a Langevin en inferencia, pero el muestreo sigue siendo demasiado caro si se hace en cada paso de entrenamiento. |
| [27:09](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=1629s) | **Score function y su independencia de la función de partición** | Se define el score como gradiente del log-likelihood respecto de x, se muestra con ejemplos gaussianos y de mezcla de gaussianas que no depende de Z, y se lo interpreta como campo vectorial conservativo. |
| [34:39](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=2079s) | **Fisher divergence como alternativa al KL** | Se propone comparar p y q por la diferencia L2 entre sus scores, lo que da una pérdida que no requiere la función de partición y se relaciona con la derivada del KL al convolucionar con ruido. |
| [40:31](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=2431s) | **Integración por partes para eliminar el score de los datos** | Se reescribe el término cruzado de la Fisher divergence con integración por partes, asumiendo que pdata decae en los bordes, para obtener una pérdida que solo depende del modelo. |
| [49:49](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=2989s) | **Score matching con muestras y traza del Hessiano** | Se llega a la pérdida de score matching estimable con datos de entrenamiento, con la traza del Hessiano como término costoso, y se discute su intuición de que los datos sean máximos locales. |
| [57:14](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=3434s) | **Noise contrastive estimation con Z aprendible** | Se entrena un discriminador cuya forma funcional es el cociente entre el modelo EBM y el ruido, tratando la función de partición como un parámetro más que se optimiza con cross-entropy. |
| [1:11:34](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=4294s) | **Dudas sobre ruido, Z estimado y muestreo** | Se responden preguntas sobre cómo muestrear en NCE, por qué un Z estimado no es la función de partición real, y cómo influye la elección de la distribución de ruido. |
| [1:17:59](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=4679s) | **NCE frente a GANs: diferencias de entrenamiento** | Se comparan NCE y GANs: ambos entrenan un clasificador con cross-entropy, pero NCE no tiene minimax, fija el ruido y necesita evaluar su likelihood. |
| [1:20:38](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=4838s) | **Flow contrastive estimation: ruido aprendido adversarialmente** | Se presenta una variante donde la distribución de ruido es un normalizing flow entrenado en modo minimax para dificultar al discriminador, con muestras generadas por el flow. |
| [1:22:46](https://www.youtube.com/watch?v=Nci1Bepcy0g&t=4966s) | **Cierre de la clase y muestras del paper** | Se cierra la clase por falta de tiempo mostrando muestras generadas por el flow y anticipando que score matching es la base de los modelos de difusión. |

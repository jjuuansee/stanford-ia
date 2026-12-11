# Lecture 1 - Diffusion

**CME296 — Diffusion & Large Vision Models** · Clase 1 de 8 · 1 h 46 min · [Ver en YouTube](https://www.youtube.com/watch?v=tr-CUpw--ck)

## Resumen

Primera clase del curso CME296 de Stanford sobre modelos de difusión y large vision models. Tras presentar la logística y los prerrequisitos, se desarrolla el paper DDPM (proceso forward, ELBO, pérdida de regresión L2 sobre el ruido, entrenamiento e inferencia) y se cierra con DDIM, que elimina la estocasticidad para saltear pasos y acelerar la generación.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Diffusion, DDPM, Forward process, Noise schedule, Gaussiana isotrópica, ELBO, KL divergence, Regla de Bayes, Proceso de Markov, Predicción de ruido (L2), DDIM, Skipping steps, FID

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tr-CUpw--ck) | **Presentación y objetivos del curso** | Los profesores se presentan, cuentan su trayectoria en visión por computadora y plantean los dos objetivos: entender los paradigmas de generación de imágenes y cómo se entrenan y evalúan los modelos. |
| [02:44](https://www.youtube.com/watch?v=tr-CUpw--ck&t=164s) | **Prerrequisitos del curso** | Se detallan los conocimientos previos esperados (álgebra lineal, probabilidad, ODEs/SDEs y bases de ML) y el énfasis en la intuición por sobre el detalle matemático. |
| [06:01](https://www.youtube.com/watch?v=tr-CUpw--ck&t=361s) | **Logística, exámenes y materiales** | Se explican el formato de dos unidades, los dos exámenes de papel y lápiz, la publicación de slides, cheat sheets y los canales de comunicación. |
| [10:18](https://www.youtube.com/watch?v=tr-CUpw--ck&t=618s) | **Mapa del curso y notaciones** | Se presenta el recorrido de las ocho clases (paradigmas de generación, condicionamiento, arquitecturas, entrenamiento, destilación y evaluación) y la advertencia sobre las notaciones inconsistentes entre papers. |
| [17:20](https://www.youtube.com/watch?v=tr-CUpw--ck&t=1040s) | **Generación desde ruido y por qué** | Se plantea el problema de muestrear de la distribución de datos y se justifica partir de ruido gaussiano: es fácil de muestrear, aporta aleatoriedad y simplifica la matemática, con la analogía del escultor. |
| [23:41](https://www.youtube.com/watch?v=tr-CUpw--ck&t=1421s) | **Procesos forward y reverse en DDPM** | Se define el forward process que corrompe imágenes con ruido y el reverse process que se aprende para denoisar, y se explica cómo representar imágenes como vectores de píxeles. |
| [28:55](https://www.youtube.com/watch?v=tr-CUpw--ck&t=1735s) | **Gaussianas multivariadas y noise schedule** | Se repasan las gaussianas para vectores con covarianza isotrópica, se define el ruido estándar y la fórmula variance preserving con el noise schedule de betas crecientes. |
| [39:14](https://www.youtube.com/watch?v=tr-CUpw--ck&t=2354s) | **Forma cerrada de xt a partir de x0** | Se deriva en el pizarrón que, sumando gaussianas independientes, se puede pasar directo de x0 a xt usando alpha bar, el producto de los alphas. |
| [46:45](https://www.youtube.com/watch?v=tr-CUpw--ck&t=2805s) | **Maximum likelihood y marginalización** | Se plantea maximizar la log-probabilidad de los datos, se repasan probabilidad conjunta, regla de la cadena y marginalización, y se muestra que marginalizar sobre todas las trayectorias es intratable. |
| [57:17](https://www.youtube.com/watch?v=tr-CUpw--ck&t=3437s) | **Derivación del ELBO y KL divergence** | Se usa el truco de multiplicar por q y la desigualdad de Jensen para obtener el ELBO, y se lo expresa con un término de KL divergence entre q y p theta. |
| [1:08:52](https://www.youtube.com/watch?v=tr-CUpw--ck&t=4132s) | **Tractabilidad vía Bayes y Markov** | Aplicando la regla de Bayes y la propiedad de Markov se muestra que q(xt-1\|xt,x0) es gaussiana con media conocida, y que p theta se modela también como gaussiana. |
| [1:18:29](https://www.youtube.com/watch?v=tr-CUpw--ck&t=4709s) | **Pérdida de DDPM: regresión sobre el ruido** | La KL entre dos gaussianas se simplifica a una regresión L2 entre el ruido predicho y el real, condicionada al paso t, con pesos que se pueden fijar en 1. |
| [1:27:15](https://www.youtube.com/watch?v=tr-CUpw--ck&t=5235s) | **Algoritmos de entrenamiento e inferencia** | Se resume el entrenamiento (muestrear imagen, ruido y t, predecir el ruido, backpropagation) y la inferencia paso a paso desde ruido hasta imagen limpia. |
| [1:29:22](https://www.youtube.com/watch?v=tr-CUpw--ck&t=5362s) | **Acelerar la inferencia: saltear pasos** | Se motiva el costo de las T iteraciones y se prueba saltear pasos con la fórmula de DDPM, que empeora la calidad por la estocasticidad entre pasos. |
| [1:35:19](https://www.youtube.com/watch?v=tr-CUpw--ck&t=5719s) | **DDIM: generación determinística** | Se busca una familia q sigma con los mismos marginales que DDPM y sigma igual a 0, lo que da un proceso implícito donde la aleatoriedad solo aparece en el ruido inicial. |
| [1:41:50](https://www.youtube.com/watch?v=tr-CUpw--ck&t=6110s) | **Speedup con DDIM y resumen** | Se aplica DDIM sobre una secuencia reducida de pasos con speedups de 10 a 50x, se muestra el trade-off con FID y se resume el razonamiento de DDPM a DDIM. |

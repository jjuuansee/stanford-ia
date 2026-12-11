# Lecture 14 - Energy Based Models

**CS236 — Deep Generative Models (2023)** · Clase 14 de 18 · 1 h 25 min · [Ver en YouTube](https://www.youtube.com/watch?v=E69Lp_T9nVg)

## Resumen

Clase de Stanford CS236 (2023) sobre score-based models y modelos de difusión. Explica por qué el score matching directo falla en alta dimensión, cómo el denoising score matching y el uso de múltiples niveles de ruido (annealed Langevin dynamics) resuelven el problema, y cómo la generación pasa a ser resolver una SDE/ODE inversa en tiempo continuo, con preguntas frecuentes de la audiencia.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Score matching, Denoising score matching, Sliced score matching, Langevin dynamics, Annealed Langevin dynamics, Niveles de ruido (sigma), Noise-conditional score network, Función de pérdida ponderada, Stochastic differential equation (SDE), Proceso inverso en tiempo, Ecuación diferencial ordinaria y flujos normalizantes, Modelos de difusión

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=E69Lp_T9nVg) | **Repaso de score matching y sus limitaciones** | Se recuerda que el score es un campo vectorial y que el score matching clásico no escala en alta dimensión por el término de la traza del Jacobiano. |
| [02:17](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=137s) | **Denoising y sliced score matching como alternativas** | Se explican las dos formas de hacer el score matching escalable: denoising score matching, que estima el score de la densidad con ruido, y sliced score matching, que usa proyecciones aleatorias. |
| [07:19](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=439s) | **Problemas de Langevin dynamics y el rol del ruido** | Se analizan los fallos de estimar scores en regiones de baja densidad y en variedades de baja dimensión, y cómo agregar ruido ayuda a estimarlos mejor. |
| [12:13](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=733s) | **Dilema de la cantidad de ruido en el entrenamiento** | Se discute el compromiso entre agregar poco ruido (muestras limpias pero scores malos) y mucho ruido (scores buenos pero de una distribución equivocada), con preguntas de la audiencia. |
| [24:04](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=1444s) | **Múltiples niveles de ruido y annealed Langevin dynamics** | Se presenta la idea de estimar scores de los datos con varios niveles de ruido y generar muestras bajando el ruido gradualmente con Langevin. |
| [29:03](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=1743s) | **Red condicionada por sigma y pérdida ponderada** | Se describe una única red que recibe el nivel de ruido como entrada y se entrena con una mezcla ponderada de objetivos de denoising score matching. |
| [40:03](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=2403s) | **Elección de los niveles de ruido y pesos** | Se definen el ruido máximo (distancia entre datos), el mínimo, la progresión geométrica entre niveles y la función de pesos lambda. |
| [49:28](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=2968s) | **Ruido continuo y proceso de difusión hacia adelante** | Se pasa de un número finito de niveles a un índice continuo t, describiendo el proceso como una SDE que va de datos a ruido puro. |
| [57:15](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=3435s) | **Generación resolviendo la SDE inversa** | Se muestra cómo generar muestras invirtiendo el tiempo de la SDE con el score estimado y discretizándola como en Langevin. |
| [1:03:17](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=3797s) | **Comparación con GANs y resultados de calidad** | Se discute por qué estos modelos superan a los GANs en la práctica (inferencia costosa, entrenamiento estable) y se muestran resultados en imágenes de alta resolución. |
| [1:16:13](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=4573s) | **Preguntas sobre memorización y overfitting** | Se responde si los modelos generan imágenes nuevas o memorizan el dataset, y se mencionan limitaciones como las manos. |
| [1:20:04](https://www.youtube.com/watch?v=E69Lp_T9nVg&t=4804s) | **Conexión con flujos normalizantes y ODE** | Se explica que la SDE tiene una ODE equivalente con las mismas marginales, lo que la convierte en un flujo normalizante de profundidad infinita con likelihood calculable. |

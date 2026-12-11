# Lecture 9 - GANs

**CS236 — Deep Generative Models (2023)** · Clase 9 de 18 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=3Zv-gokhLu8)

## Resumen

La clase presenta las GAN (redes generativas adversarias) como una alternativa a maximum likelihood para entrenar modelos generativos. Explica por qué una buena likelihood no garantiza buenas muestras, cómo un discriminador aprendido funciona como estadístico de prueba, y que este objetivo equivale a minimizar la divergencia Jensen-Shannon. También cubre los problemas prácticos de entrenamiento: inestabilidad y mode collapse.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** GAN, Generador y discriminador, Maximum likelihood, KL divergence, Jensen-Shannon divergence, Two-sample test, Test statistic, Discriminador óptimo (density ratio), Objetivo minimax, Mode collapse, Inestabilidad de entrenamiento, Calidad de muestras vs likelihood

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3Zv-gokhLu8) | **Repaso de modelos generativos y maximum likelihood** | Se recuerda el enfoque general de modelos generativos y por qué maximum likelihood es un objetivo de entrenamiento natural y eficiente. |
| [03:16](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=196s) | **Límites de maximum likelihood para la calidad de muestras** | Se argumenta que la similitud medida por KL no siempre se correlaciona con la calidad perceptual de las muestras generadas. |
| [08:04](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=484s) | **Contraejemplos: likelihood alta con muestras malas** | Se muestra con una mezcla que un modelo puede tener likelihood alta generando casi solo ruido, y se discute el caso de overfitting como ejemplo inverso. |
| [19:58](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=1198s) | **La idea de GAN: comparar distribuciones sin likelihood** | Se plantea cambiar la medida de similitud entre distribuciones para ganar flexibilidad en la arquitectura del modelo. |
| [21:32](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=1292s) | **Tests de dos muestras y estadísticos de prueba** | Se define el problema de decidir si dos conjuntos de muestras provienen de la misma distribución y por qué un estadístico fijo hecho a mano resulta insuficiente en altas dimensiones. |
| [34:04](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=2044s) | **Aprender el estadístico con un clasificador** | Se propone entrenar un clasificador binario (discriminador) para distinguir datos reales de muestras falsas y usar su pérdida como estadístico de comparación. |
| [38:15](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=2295s) | **Entrenamiento del discriminador y lectura de su pérdida** | Se explica por qué una pérdida alta indica distribuciones similares y por qué el discriminador puede tener cualquier arquitectura, dado que solo necesita clasificar. |
| [47:44](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=2864s) | **Discriminador óptimo como cociente de densidades** | Usando la regla de Bayes se muestra que el discriminador óptimo es P_data / (P_data + P_θ), y que vale 1/2 cuando ambas distribuciones coinciden. |
| [52:26](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=3146s) | **El generador y el juego minimax** | Se describe el generador como un sampler determinístico a partir de ruido z, sin necesidad de que sea invertible, y se plantea el juego entre generador y discriminador. |
| [56:06](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=3366s) | **Objetivo minimax y divergencia Jensen-Shannon** | Al reemplazar el discriminador óptimo, el objetivo del generador resulta ser la divergencia Jensen-Shannon, simétrica y con óptimo global en la igualdad de distribuciones. |
| [1:01:27](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=3687s) | **Pros, contras y algoritmo de entrenamiento alternado** | Se resumen las ventajas (solo hace falta muestrear, generación en un paso) y la dificultad de optimizar un minimax, y se describe el ciclo de actualizaciones alternadas de discriminador y generador. |
| [1:06:44](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=4004s) | **Visualización 1D de la dinámica del entrenamiento** | Con un ejemplo unidimensional se muestra cómo el discriminador y el generador se acercan a la distribución de datos hasta confundir al discriminador. |
| [1:10:27](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=4227s) | **Inestabilidad y mode collapse en GANs** | Se explica que el entrenamiento oscila sin criterio claro de parada y que el generador puede colapsar en pocos modos, a diferencia de la KL que cubre todo el soporte. |
| [1:15:23](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=4523s) | **GANs frente a modelos de difusión** | Se explica por qué los modelos de difusión son hoy más populares (pérdida clara, sin inestabilidad) y que los discriminadores siguen siendo útiles combinados con otros modelos. |
| [1:17:31](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=4651s) | **Preguntas finales y anécdota del cuadro de Christie's** | Se responden preguntas sobre inicialización con VAE pre-entrenado y se comenta la subasta de un retrato generado por GAN en Christie's. |

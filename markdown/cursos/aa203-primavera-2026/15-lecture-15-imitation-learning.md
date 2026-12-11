# Lecture 15: Imitation Learning

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 15 de 19 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=udHX5Auj7ik)

## Resumen

Clase de imitation learning centrada en behavior cloning: se presentan sus problemas típicos (compounding errors/covariate shift y comportamiento multimodal) y los remedios a nivel de algoritmos (DAgger), recolección de datos y modelos expresivos (GMM, autoregresivos, diffusion, flow matching, action chunking). Cierra con variantes tipo RL vía supervised learning (filtrado, weighting, goal-conditioning) y una introducción a inverse reinforcement learning.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** behavior cloning, covariate shift, compounding errors, DAgger, data augmentation, comportamiento multimodal, Gaussian mixture model, autoregressive discretization, diffusion, flow matching, action chunking, inverse reinforcement learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=udHX5Auj7ik) | **Recap y hoja de ruta de la clase** | Se retoma el panorama de imitation learning (behavior cloning vs inverse RL) y se plantea el plan de la clase. |
| [03:13](https://www.youtube.com/watch?v=udHX5Auj7ik&t=193s) | **Behavior cloning como supervised learning** | Se repasa que behavior cloning es aprendizaje supervisado de comportamiento y se pregunta si alcanza con eso. |
| [04:49](https://www.youtube.com/watch?v=udHX5Auj7ik&t=289s) | **Compounding errors y covariate shift** | Se explica por qué violar el supuesto IID hace que las distribuciones de estados del experto y del learner diverjan y los errores crezcan cuadráticamente. |
| [09:56](https://www.youtube.com/watch?v=udHX5Auj7ik&t=596s) | **Comportamiento multimodal y MSE** | Se muestra que ajustar con mean squared error una política multimodal predice la media, que es justo la peor acción. |
| [12:36](https://www.youtube.com/watch?v=udHX5Auj7ik&t=756s) | **Mapa de remedios y valor de datos correctivos** | Se presenta el modelo mental (algoritmos, datos, modelos expresivos) y la paradoja de que datos con errores y recuperaciones valen más que demostraciones perfectas. |
| [16:15](https://www.youtube.com/watch?v=udHX5Auj7ik&t=975s) | **Algoritmo DAgger** | Se detalla el pseudocódigo de data aggregation: rollouts del learner, relabeling por el experto, agregación y reentrenamiento iterativo. |
| [20:07](https://www.youtube.com/watch?v=udHX5Auj7ik&t=1207s) | **Preguntas y variantes de DAgger** | Se discuten human-gated DAgger, métodos basados en confianza y el uso de DAgger para destilar expertos costosos. |
| [26:32](https://www.youtube.com/watch?v=udHX5Auj7ik&t=1592s) | **Data augmentation: NVIDIA y drone** | Con los casos de conducción de NVIDIA y navegación de quadrotors en senderos se ve cómo las cámaras laterales generan datos correctivos ficticios. |
| [35:14](https://www.youtube.com/watch?v=udHX5Auj7ik&t=2114s) | **Historia de observaciones** | Se argumenta que incluir observaciones pasadas con modelos de secuencia ayuda cuando el estado es solo parcialmente observado. |
| [38:54](https://www.youtube.com/watch?v=udHX5Auj7ik&t=2334s) | **Distribuciones discretas vs continuas** | Se comparan salidas categóricas discretizadas (cross entropy) y Gaussianas continuas en su capacidad de capturar multimodalidad. |
| [43:36](https://www.youtube.com/watch?v=udHX5Auj7ik&t=2616s) | **Gaussian mixture models** | Se propone una mezcla de k Gaussianas como salida más expresiva, con k como hiperparámetro. |
| [46:20](https://www.youtube.com/watch?v=udHX5Auj7ik&t=2780s) | **Discretización autoregresiva con transformers** | Se descompone la distribución conjunta de acciones en condicionales unidimensionales, como hacen los transformers en políticas robóticas. |
| [52:41](https://www.youtube.com/watch?v=udHX5Auj7ik&t=3161s) | **Diffusion y flow matching** | Se explica cómo transformar ruido en muestras de la distribución objetivo aprendiendo el denoising o un vector field integrado con Euler. |
| [1:00:05](https://www.youtube.com/watch?v=udHX5Auj7ik&t=3605s) | **Action chunking y ejemplos** | Se presenta la predicción de k acciones por vez, con sus ventajas de inferencia y suavidad, y los ejemplos de Diffusion Policy y Robotics Transformer. |
| [1:05:25](https://www.youtube.com/watch?v=udHX5Auj7ik&t=3925s) | **Pros y contras de behavior cloning** | Se resumen los beneficios (simple, eficiente, sin reward) y las limitaciones (calidad de demos, generalización, falta de exploración). |
| [1:08:03](https://www.youtube.com/watch?v=udHX5Auj7ik&t=4083s) | **Filtrado, weighting y goal-conditioning** | Se reintroduce el reward para filtrar o ponderar demostraciones y se condiciona la política en metas o recompensa deseada. |
| [1:15:28](https://www.youtube.com/watch?v=udHX5Auj7ik&t=4528s) | **Inverse RL y cierre** | Se introduce inverse RL con su esquema alternado de reward y política, el problema de reward ambiguity, y se concluye la clase. |

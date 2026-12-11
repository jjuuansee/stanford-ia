# Lecture 15 - Evaluation of Generative Models

**CS236 — Deep Generative Models (2023)** · Clase 15 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=MJt_ahtO-to)

## Resumen

La clase trata sobre cómo evaluar modelos generativos, un problema difícil porque no hay una tarea única ni consenso sobre la métrica correcta. Se repasan métricas basadas en likelihood y compresión, métodos para estimar densidades, evaluación humana, Inception Score, FID y KID, y finalmente la evaluación de representaciones y de modelos de lenguaje mediante prompting y benchmarks.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** evaluación de modelos generativos, likelihood y average log likelihood, compresión y código de longitud variable, perplexity, kernel density estimation y bandwidth, importance sampling y annealed importance sampling, evaluación humana (HYPE), Inception Score (sharpness y diversity), FID y KID (MMD en espacio de features), clustering y métricas de homogeneidad, disentanglement, prompting few-shot

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MJt_ahtO-to) | **Introducción y repaso de familias de modelos generativos** | Se presenta el objetivo de la clase y se repasan las familias de modelos (autoregresivos, flujos, VAE, EBM, GAN, score-based) y los objetivos de entrenamiento vistos antes. |
| [03:15](https://www.youtube.com/watch?v=MJt_ahtO-to&t=195s) | **Por qué evaluar y qué tarea define la calidad** | Se explica que comparar modelos generativos es difícil porque no está claro qué tarea importa: density estimation, compresión, generación de muestras, representaciones o prompting. |
| [08:32](https://www.youtube.com/watch?v=MJt_ahtO-to&t=512s) | **Likelihood, compresión y perplexity** | Se muestra que maximizar likelihood equivale a comprimir datos, con códigos de longitud proporcional a log(1/p), arithmetic coding y la perplexity usada en modelos de lenguaje. |
| [13:50](https://www.youtube.com/watch?v=MJt_ahtO-to&t=830s) | **Compresión como camino a la inteligencia: Hutter Prize y Shannon** | Se discute por qué comprimir bien requiere detectar patrones y estructura, se citan el Hutter Prize y el experimento de Shannon con humanos prediciendo caracteres, y se comparan con LLMs. |
| [18:40](https://www.youtube.com/watch?v=MJt_ahtO-to&t=1120s) | **Limitaciones de likelihood y modelos sin verosimilitud** | Se señala que la compresión trata todos los bits por igual, y que GANs, EBMs y VAEs no permiten comparar likelihoods directamente, salvo cotas como el ELBO. |
| [22:27](https://www.youtube.com/watch?v=MJt_ahtO-to&t=1347s) | **Estimación de densidad con kernels y bandwidth** | Se explica cómo aproximar la densidad a partir de muestras con histogramas y kernel density estimation gaussiano, el rol del bandwidth y por qué el método falla en alta dimensión. |
| [32:06](https://www.youtube.com/watch?v=MJt_ahtO-to&t=1926s) | **Likelihood en VAEs: importance sampling** | Se describe cómo estimar la likelihood de un VAE integrando sobre las variables latentes y por qué conviene annealed importance sampling cuando prior y posterior difieren mucho. |
| [34:15](https://www.youtube.com/watch?v=MJt_ahtO-to&t=2055s) | **Calidad de muestras y evaluación humana** | Se presenta la evaluación humana como estándar de oro, con sus costos y su sensibilidad al diseño, y el método perceptual de tiempo de exposición para distinguir real de falso. |
| [39:29](https://www.youtube.com/watch?v=MJt_ahtO-to&t=2369s) | **Inception Score: sharpness y diversity** | Se explica el Inception Score combinando la entropía condicional del clasificador (nitidez) con la entropía de la distribución marginal (diversidad) y sus fallas conocidas. |
| [47:18](https://www.youtube.com/watch?v=MJt_ahtO-to&t=2838s) | **FID y KID: comparación de features reales y generadas** | Se explica el FID como distancia de Wasserstein entre gaussianas ajustadas a features de una red preentrenada, y el KID como test de dos muestras con MMD, más principled pero más costoso. |
| [56:46](https://www.youtube.com/watch?v=MJt_ahtO-to&t=3406s) | **Métricas para text-to-image y benchmark HEIM** | Se amplía la evaluación a alineación con el caption, robustez, sesgos y toxicidad, presentando el benchmark HEIM de Stanford para modelos text-to-image. |
| [58:50](https://www.youtube.com/watch?v=MJt_ahtO-to&t=3530s) | **Evaluación de representaciones: clustering** | Se plantea cómo medir features no supervisadas agrupando con K-means y usando métricas como completeness, homogeneity y V-measure, y se muestra la ambigüedad al comparar dos embeddings. |
| [1:03:38](https://www.youtube.com/watch?v=MJt_ahtO-to&t=3818s) | **Reconstrucción y disentanglement de representaciones** | Se evalúa la reconstrucción desde el espacio latente (compresión lossy frente a JPEG) y el disentanglement, que busca factores de variación independientes, y se advierte que es imposible aprenderlo sin etiquetas. |
| [1:08:37](https://www.youtube.com/watch?v=MJt_ahtO-to&t=4117s) | **Prompting para resolver tareas con modelos de lenguaje** | Se muestra cómo convertir una tarea como análisis de sentimiento en predicción del siguiente token usando ejemplos en el prompt. |
| [1:13:24](https://www.youtube.com/watch?v=MJt_ahtO-to&t=4404s) | **Benchmarks multitarea para modelos de lenguaje** | Se describen HELM de Stanford y el benchmark colaborativo de más de 200 tareas como formas de comparar LLMs en muchos escenarios y métricas. |
| [1:15:32](https://www.youtube.com/watch?v=MJt_ahtO-to&t=4532s) | **Prompting en imágenes y zero-shot en modelos grandes** | Se discute que el prompting es menos natural para modelos que generan imágenes y se explica que el zero-shot de modelos grandes sale de preentrenamiento más instruction tuning. |
| [1:17:35](https://www.youtube.com/watch?v=MJt_ahtO-to&t=4655s) | **Fine-tuning con preferencias humanas** | Se explica cómo ajustar un modelo de difusión con datos de preferencia humana y se comparan costos, expertise y ventajas de prompting frente a fine-tuning. |
| [1:20:20](https://www.youtube.com/watch?v=MJt_ahtO-to&t=4820s) | **Cierre: evaluación generativa sigue abierta** | Se concluye que no hay una métrica definitiva, que los benchmarks grandes plantean el problema de cómo ponderar tareas y métricas, y se remite a ideas útiles para el proyecto. |

# Lecture 18 - Diffusion Models for Discrete Data

**CS236 — Deep Generative Models (2023)** · Clase 18 de 18 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=mCaRNnEnYwA)

## Resumen

La clase muestra cómo extender score matching y los modelos de difusión a datos discretos como texto, ADN o moléculas, aprendiendo ratios de probabilidad (concrete score) con una pérdida llamada score entropy. Con un proceso de difusión discreto, el modelo logra competir con los autoregresivos en calidad de generación y en perplejidad.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** difusión discreta, concrete score, score entropy, denoising score entropy, matriz de tasas Q, modelos autoregresivos, perplejidad, cota de log-verosimilitud, tau-leaping, infilling, espacios discretos vs continuos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mCaRNnEnYwA) | **Marco general del modelado generativo** | Presentación del lector invitado y planteo de ajustar p_theta a los datos para generar muestras nuevas. |
| [01:40](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=100s) | **Espacios continuos frente a espacios discretos** | Por qué los modelos continuos se apoyan en interpolar entre imágenes, mientras que los datos discretos forman un lattice sin puntos intermedios válidos. |
| [03:45](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=225s) | **Relevancia de los datos discretos: texto, ADN y VQGAN** | Motivación con LLMs, moléculas y proteínas, y la vuelta a representaciones discretas también en imágenes. |
| [06:51](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=411s) | **Por qué flows, GANs y embeddings continuos fallan** | Los cambios de variable y el backpropagation no funcionan con valores discretos, y discretizar embeddings continuos da un mal sesgo inductivo. |
| [12:41](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=761s) | **Modelo autoregresivo: ventajas y limitaciones** | Descomposición token a token, su escalabilidad y sesgo de izquierda a derecha, junto con críticas como el drift y la lentitud del muestreo. |
| [17:21](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=1041s) | **Hoja de ruta: extender score matching a discreto** | Por qué no se puede modelar p_theta(x) directamente por la normalización y las tres preguntas que guían el resto de la charla. |
| [19:34](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=1174s) | **Gradiente discreto y concrete score** | La diferencia finita como generalización del gradiente y el modelado de ratios entre secuencias que difieren en una sola posición. |
| [22:47](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=1367s) | **Score entropy y denoising score entropy** | Pérdida que recupera la razón verdadera p_y/p_x y su versión denoising, que evita necesitar la distribución de datos. |
| [29:36](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=1776s) | **Difusión discreta con matriz de tasas Q** | Procesos de Markov de tiempo continuo, condiciones de la matriz Q y ejemplos con transiciones uniform y mask. |
| [36:55](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=2215s) | **Proceso inverso y muestreo con ratios aprendidos** | Construcción de la matriz reversa con el concrete score aprendido y el truco de desenmascarar varios tokens en un mismo paso. |
| [41:42](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=2502s) | **Muestras de texto y comparación con GPT-2** | Ejemplos generados, SEDD frente a GPT-2 en calidad y velocidad según la cantidad de pasos, y generación controlable con infilling. |
| [46:59](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=2819s) | **Perplejidad y cota de verosimilitud** | Definición de perplejidad y la cota de log-verosimilitud derivada del denoising score entropy, análoga al ELBO de un VAE. |
| [49:37](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=2977s) | **Resultados de perplejidad en benchmarks** | Comparación con GPT-2 en WikiText, PTB y OpenWebText, donde el modelo discreto queda cerca del baseline o lo supera. |
| [51:42](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=3102s) | **Resumen de conclusiones y divergencias KL** | Síntesis de que la difusión discreta desafía al autoregresivo, con comentarios sobre cobertura de modos frente a leakage. |
| [54:23](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=3263s) | **Difusión continua sobre tokens y tau-leaping** | Por qué embeber tokens en un espacio continuo empeora la verosimilitud y cómo tau-leaping permite saltos aproximadamente independientes con pasos chicos. |
| [57:02](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=3422s) | **Arquitectura no causal y métricas de calidad** | Transformer sin máscara causal al estilo BERT, comparación entre transiciones uniform y mask, y métricas como generative perplexity y Fréchet distance. |
| [59:09](https://www.youtube.com/watch?v=mCaRNnEnYwA&t=3549s) | **Costo de la exponencial matricial y cierre** | Calcular exp(Qt) con vocabularios de unos 50.000 tokens es muy costoso y no encaja bien con CUDA; cierre de la clase. |

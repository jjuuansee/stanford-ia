# Lecture 7 - Evaluation

**CME296 — Diffusion & Large Vision Models** · Clase 7 de 8 · 1 h 41 min · [Ver en YouTube](https://www.youtube.com/watch?v=iNaRBp4T57Q)

## Resumen

Clase sobre cómo evaluar la calidad de modelos text-to-image, según dos ejes: estética y prompt adherence. Recorre evaluación humana (ratings, pass rate, win rate, Elo), métricas automáticas (FID, CLIP score, PickScore, MSE, PSNR, SSIM, LPIPS) y evaluación con MLLM-as-a-Judge (TIFA, VQA score, VIEScore), cerrando con benchmarks como GenEval y DPG-Bench.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** Aesthetics vs prompt adherence, Win rate y Elo rating, Fréchet Inception Distance (FID), CLIP score y PickScore, MSE y PSNR, SSIM, LPIPS, MLLM-as-a-Judge, TIFA, VQA score, VIEScore, GenEval y DPG-Bench

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iNaRBp4T57Q) | **Repaso del ciclo de entrenamiento** | Se recapitula la clase anterior: distribución de time steps, timestep shift, pre-training, post-training, personalización con DreamBooth y distillation. |
| [05:02](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=302s) | **Por qué es difícil evaluar imágenes** | Con ejemplos de un teddy bear leyendo un libro se separan los dos ejes principales, estética y prompt adherence, y se mencionan safety, diversidad y bias. |
| [11:23](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=683s) | **Evaluación humana: ratings y pass rate** | Se comparan la escala de 1 a 5 y el rating binario, con sus ventajas y el ruido que introducen. |
| [15:03](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=903s) | **Comparaciones por pares y win rate** | La comparación pairwise reduce el ruido, pero el win rate no considera la fuerza del oponente ni escala bien en un leaderboard. |
| [19:48](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=1188s) | **Elo rating y límites de los humanos** | Se calcula el expected score y el delta para actualizar el rating, y se discuten el costo, la lentitud y la subjetividad de evaluar con personas. |
| [26:48](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=1608s) | **Métricas reference-free: FID** | Se compara la distribución de imágenes reales y generadas en el espacio de un encoder Inception usando media y covarianza, con la derivación desde la distancia de Wasserstein. |
| [33:49](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=2029s) | **Preguntas y limitaciones de FID** | Se discuten el tamaño de muestra (FID-50k), los datasets de referencia, el supuesto gaussiano y por qué la comunidad sigue usando FID. |
| [42:48](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=2568s) | **CLIP score y PickScore** | Se miden la prompt adherence con un modelo CLIP y la preferencia humana global con un CLIP entrenado sobre datos de preferencias. |
| [45:26](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=2726s) | **Métricas reference-based: MSE y PSNR** | Para VAEs y edición de imágenes se comparan píxeles con MSE y PSNR, y se explica la analogía de la bombilla para el logaritmo. |
| [52:03](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=3123s) | **SSIM y coeficiente de Dice** | Se deriva la similitud estructural a partir de luminancia, contraste y estructura por patches, junto con la intuición del coeficiente de Dice. |
| [1:01:09](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=3669s) | **LPIPS y preguntas** | LPIPS compara features de un encoder preentrenado (VGG o AlexNet) con pesos alineados a la percepción humana. |
| [1:05:00](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=3900s) | **LLMs multimodales como base para evaluar** | Se contrastan las arquitecturas con cross-attention como Flamingo y las de tokens de imagen y texto en un decoder como LLaVA. |
| [1:13:29](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=4409s) | **TIFA y descomposición en preguntas** | Se descompone el prompt en preguntas atómicas de sí o no que un MLLM responde, para poder depurar qué falla. |
| [1:17:40](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=4660s) | **Límites de CLIP score y VQA score** | CLIP no capta sutilezas semánticas, y el VQA score usa la probabilidad del token yes de un MLLM, aunque requiere acceso a las probabilidades y es costoso. |
| [1:24:09](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=5049s) | **VIEScore y MLLM-as-a-Judge** | Se evalúa con rúbricas genéricas de semantic consistency y perceptual quality, y se calibra el juez contra ratings humanos. |
| [1:29:32](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=5372s) | **Modos de juicio y buenas prácticas** | Se comparan pointwise, pairwise y ranking, y se recomienda razonar antes de puntuar, usar temperatura cero, intercambiar posiciones y alinear con humanos. |
| [1:34:12](https://www.youtube.com/watch?v=iNaRBp4T57Q&t=5652s) | **Benchmarks de generación de imágenes** | Se presentan GenEval, DPG-Bench, LongText-Bench y un benchmark de ediciones, y se advierte sobre el sesgo al elegir imágenes de muestra. |

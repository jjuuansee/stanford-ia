# Lecture 6 - Model Training

**CME296 — Diffusion & Large Vision Models** · Clase 6 de 8 · 1 h 40 min · [Ver en YouTube](https://www.youtube.com/watch?v=IvXTl3yj-4Y)

## Resumen

Clase de Stanford CME296 sobre cómo entrenar en la práctica un modelo de generación de imágenes a partir de texto. Cubre trucos de entrenamiento (muestreo de time steps, shifting por resolución, REPA), el ciclo pre-training, post-training y tuning (DreamBooth + LoRA), y técnicas de distillation para generar en pocos pasos.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Flow matching loss, Logit-normal time step sampling, Time step shifting por resolución, REPA (Representation Alignment), Curriculum learning, Reward feedback learning, Flow-GRPO, Diffusion DPO, Prompt enhancement, DreamBooth + LoRA, Progressive distillation, InstaFlow y reflow, Consistency models y distribution matching

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IvXTl3yj-4Y) | **Recap de arquitecturas: UNet y DiT** | Se repasan UNet, diffusion transformer, adaptive layer norm y MMDiT de la clase anterior. |
| [06:12](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=372s) | **Panorama del ciclo de entrenamiento** | Se presentan las etapas pre-training, post-training, tuning y distillation para producción, dejando fuera VAE y embedding models. |
| [10:23](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=623s) | **Recap de losses y flow matching** | Se repasan las tres perspectivas (DDPM, score, flow) y se adopta flow matching como loss por defecto. |
| [15:48](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=948s) | **Muestreo de time steps: logit-normal** | Se explica por qué los pasos intermedios son los más difíciles y por qué se muestrea con una logit-normal en lugar de uniforme. |
| [25:51](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=1551s) | **Time step shifting según resolución** | Se deriva con un ejemplo simplificado por qué imágenes de mayor resolución necesitan más ruido para la misma incertidumbre percibida. |
| [44:01](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=2641s) | **REPA: alineación de representaciones** | Se agrega una loss que alinea representaciones internas del DiT con las de un encoder preentrenado, acelerando el entrenamiento. |
| [49:20](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=2960s) | **Pre-training y curriculum learning** | Se habla de la importancia del pipeline de datos y de entrenar de lo fácil a lo difícil, con distintas resoluciones y prompts. |
| [52:37](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=3157s) | **Post-training: CT, SFT y preferencias** | Se distingue continued training, supervised fine-tuning y preference tuning para enseñar qué hacer y qué no hacer. |
| [56:21](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=3381s) | **Reward feedback learning** | Se entrena un reward model con Bradley-Terry y se hace backpropagation del reward hacia el modelo generador. |
| [1:00:13](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=3613s) | **Flow-GRPO y Diffusion DPO** | Se adaptan GRPO y DPO al caso de imágenes, con ventajas relativas por grupo, término KL y reward hacking. |
| [1:05:00](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=3900s) | **Prompt enhancement y analogía de cocina** | Se explica cómo reescribir prompts cortos en prompts detallados y se recapitulan las etapas con una analogía culinaria. |
| [1:09:48](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=4188s) | **Tuning: DreamBooth y LoRA** | Se personaliza el modelo con un token raro y prior preservation loss, usando LoRA para entrenar solo una fracción de los pesos. |
| [1:16:31](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=4591s) | **Distillation y progressive distillation** | Se motiva reducir los pasos de generación y se presenta la distillation progresiva que reduce a la mitad los pasos en cada etapa. |
| [1:24:38](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=5078s) | **InstaFlow: reflow más distillation** | Se combina rectified flow con un paso de distillation usando MSE y LPIPS para generar en un solo paso. |
| [1:30:28](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=5428s) | **Consistency models y LCM** | Se entrena al modelo para mapear cualquier punto de la trayectoria al resultado final, con consistency training o con un teacher. |
| [1:34:10](https://www.youtube.com/watch?v=IvXTl3yj-4Y&t=5650s) | **Distribution matching, ADD y LADD** | Se pasa de regresión al mean a objetivos de distribución y adversariales, y se cierra con los trade-offs entre técnicas. |

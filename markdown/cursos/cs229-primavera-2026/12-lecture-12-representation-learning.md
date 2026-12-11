# Lecture 12: Representation Learning

**CS229 — Machine Learning (Primavera 2026)** · Clase 12 de 17 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=_kREM2UAiJ8)

## Resumen

Cierre del tema de diffusion models con la derivación completa del loss (ELBO, términos L_t y L_1), su reparametrización como predicción de ruido y el algoritmo de training y sampling. Luego se introduce el paradigma de foundation models (pre-training y adaptación), representation learning, linear probing, fine-tuning y LP-FT, y se termina con LoRA y sus beneficios prácticos.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** diffusion model, ELBO, KL entre Gaussianas, noise prediction, foundation model, pre-training, zero-shot / few-shot, representation learning, linear probing, fine-tuning, LP-FT, LoRA, low-rank adaptation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_kREM2UAiJ8) | **Plan del curso: foundation models y LLMs** | Se anticipa la secuencia de clases sobre foundation models, LLMs autoregresivos, post-training con RL, robótica y una clase invitada de sistemas. |
| [02:15](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=135s) | **Repaso de diffusion: forward, reverse y ELBO** | Se recuerda el proceso forward de noising, el modelo reverse parametrizado y la cota ELBO con sus términos KL. |
| [05:14](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=314s) | **Término L_{t-1}: KL entre Gaussianas** | El KL entre dos Gaussianas con igual varianza se reduce a comparar las medias, lo que da la loss de reconstrucción. |
| [07:28](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=448s) | **Término del límite y término L_1** | Se muestra que un término tiende a cero y que el log-likelihood de x0 dado x1 tiene la misma forma que los demás L_t. |
| [14:13](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=853s) | **Loss unificada y su interpretación** | Se unifica la loss como suma de errores cuadráticos entre medias y se interpreta como interpolación lineal entre x0 y xt. |
| [19:00](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=1140s) | **Reparametrización como predicción de ruido** | Se deriva mu tilde por propiedades de Gaussianas conjuntas y se reparametriza la red para predecir el ruido epsilon. |
| [26:52](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=1612s) | **Algoritmos de training y sampling** | Se presenta el algoritmo de entrenamiento con ruido muestreado y el sampling que corre el proceso reverse paso a paso. |
| [32:17](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=1937s) | **Por qué funciona diffusion y preguntas** | Se discuten las intuiciones de por qué difusión funciona mejor y se responden dudas sobre actualización de parámetros y optimizadores. |
| [36:35](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=2195s) | **Paradigma de foundation models** | Se cuenta el origen del término, el cambio de paradigma tras GPT-3 y las dos fases de pre-training con datos masivos y adaptación. |
| [43:23](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=2603s) | **Adaptación: zero-shot, few-shot y datos etiquetados** | Se distinguen los regímenes de adaptación según cantidad de datos etiquetados y si se actualizan o no los parámetros. |
| [47:13](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=2833s) | **Representation learning y linear probing** | Se define una representación pre-entrenada y se entrena un linear head sobre features fijos para tareas downstream. |
| [53:04](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=3184s) | **Modelos por dominio vs. multimodales** | Se responde cómo los foundation models pasan de enfoques específicos por dominio a modelos omni multimodales. |
| [54:38](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=3278s) | **Fine-tuning y rol de la inicialización** | Se compara con linear probing y se explica que la inicialización preentrenada lleva a mejores mínimos globales en test. |
| [59:54](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=3594s) | **LP-FT: linear probe y luego fine-tuning** | Se explica la técnica de optimizar primero solo el head y después todo, para no destruir la representación. |
| [1:02:37](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=3757s) | **LoRA: adaptación de bajo rango** | Se presenta LoRA, que restringe la actualización a W + AB de rango bajo para reducir los grados de libertad. |
| [1:07:21](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=4041s) | **Costos de LoRA: cómputo y memoria** | Se analiza qué se ahorra realmente en cómputo y memoria, incluyendo gradientes, momentum de Adam y sharding con FSDP. |
| [1:13:07](https://www.youtube.com/watch?v=_kREM2UAiJ8&t=4387s) | **LoRA para servir muchos usuarios** | El beneficio principal es compartir los pesos base y cargar rápidamente adapters de bajo rango por usuario. |

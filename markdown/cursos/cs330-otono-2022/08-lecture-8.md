# Lecture 8

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 8 de 17 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=Vs85VCzug0I)

## Resumen

La clase repasa los métodos de pre-entrenamiento no supervisado basados en reconstrucción, en contraste con el contrastive learning visto antes. Explica autoencoders, masked autoencoders (BERT y MAE para imágenes), la arquitectura transformer y cómo hacer fine-tuning con LoRA, y cierra con los modelos autorregresivos como caso particular de los masked autoencoders.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Contrastive learning (triplet loss y NT-Xent), Autoencoders y bottleneck, Masked autoencoders (MAE), Masked language modeling (BERT), Self-attention (queries, keys y values), Multi-head attention, Positional embeddings, Token CLS, LoRA (Low-Rank Adaptation), Modelos autorregresivos, Máscara causal y teacher forcing, Flamingo (modelo multimodal autorregresivo)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Vs85VCzug0I) | **Repaso del setup no supervisado y contrastive learning** | Se recuerda el flujo de pre-entrenamiento y fine-tuning, y cómo el contrastive learning usa pares positivos y negativos con la pérdida NT-Xent. |
| [04:13](https://www.youtube.com/watch?v=Vs85VCzug0I&t=253s) | **Autoencoders: reconstruir la entrada como representación** | La idea es que una buena representación sirve para reconstruir el input, entrenando encoder y decoder de punta a punta con una función de distancia. |
| [06:52](https://www.youtube.com/watch?v=Vs85VCzug0I&t=412s) | **Cuellos de botella y limitaciones de los autoencoders** | Sin restricciones el modelo puede aprender la identidad, así que se agrega un bottleneck, pero este suele producir representaciones que memorizan en vez de capturar conceptos reutilizables. |
| [11:08](https://www.youtube.com/watch?v=Vs85VCzug0I&t=668s) | **Preguntas sobre memorización y motivación de MAE** | Se discuten los riesgos de privacidad de los representations memorizados y por qué conviene hacer la tarea más difícil en vez de diseñar bottlenecks perfectos. |
| [15:55](https://www.youtube.com/watch?v=Vs85VCzug0I&t=955s) | **Receta general de masked autoencoders** | Se parte la entrada en una parte enmascarada y otra objetivo, el modelo predice la parte oculta y el diseño depende de la función de enmascarado, el modelo y la distancia. |
| [17:58](https://www.youtube.com/watch?v=Vs85VCzug0I&t=1078s) | **BERT: masked language modeling y cálculo de la pérdida** | BERT predice palabras enmascaradas con un transformer y la pérdida es la cross entropy solo sobre las posiciones ocultas. |
| [20:35](https://www.youtube.com/watch?v=Vs85VCzug0I&t=1235s) | **Estrategia de enmascarado de BERT y tokens aleatorios** | Se explica el 15% de tokens elegidos con 80% mask y 20% palabras aleatorias, y por qué esto mejora la representación en fine-tuning. |
| [28:03](https://www.youtube.com/watch?v=Vs85VCzug0I&t=1683s) | **Masked autoencoders para imágenes y comparación con contrastive** | Se enmascara el 75% de los parches de la imagen, se codifican solo los visibles y se compara con MoCo: el contrastive rinde mejor con el modelo congelado, pero MAE hace mejor fine-tuning. |
| [31:44](https://www.youtube.com/watch?v=Vs85VCzug0I&t=1904s) | **Preguntas sobre contrastive vs. masked y motivación de transformers** | Se razona que el objetivo contrastivo se parece a clasificación, y se introduce el transformer como arquitectura general que sirve para cualquier modalidad. |
| [34:52](https://www.youtube.com/watch?v=Vs85VCzug0I&t=2092s) | **Transformers: tokenización, embeddings y posiciones** | Los datos se convierten en secuencias de embeddings, se agrega el token CLS y los positional embeddings, porque sin ellos el modelo sería invariante a la permutación. |
| [40:36](https://www.youtube.com/watch?v=Vs85VCzug0I&t=2436s) | **Bloque del transformer: normalización y self-attention** | Se describe un bloque con normalización por token y self-attention, donde la matriz T por T pondera las interacciones entre posiciones con softmax sobre productos Q y K. |
| [45:18](https://www.youtube.com/watch?v=Vs85VCzug0I&t=2718s) | **Multi-head attention, MLP y detalles de implementación** | Se explica que varias cabezas capturan sentidos distintos, que el MLP se aplica por posición con pesos compartidos y que la normalización suele ir después de la conexión residual. |
| [50:27](https://www.youtube.com/watch?v=Vs85VCzug0I&t=3027s) | **Fine-tuning y el uso del token CLS** | Se describe cómo tomar la representación del CLS para entrenar un head nuevo y las opciones de congelar, fine-tunear todo o agregar parámetros nuevos. |
| [53:05](https://www.youtube.com/watch?v=Vs85VCzug0I&t=3185s) | **LoRA: fine-tuning de bajo rango** | LoRA suma a los pesos congelados un producto de matrices de rango bajo, lo que preserva el conocimiento original y reduce muchísimo los parámetros a guardar, y se compara con in-context learning en few-shot. |
| [1:02:24](https://www.youtube.com/watch?v=Vs85VCzug0I&t=3744s) | **Modelos autorregresivos: predicción del siguiente token** | Se plantea predecir cada token a partir de su prefijo, lo que evita elegir una estrategia de enmascarado y usa todos los tokens como target. |
| [1:06:34](https://www.youtube.com/watch?v=Vs85VCzug0I&t=3994s) | **Caché de representaciones, máscara causal y teacher forcing** | La máscara causal permite reutilizar representaciones de prefijos para entrenar de forma eficiente, y en entrenamiento se usa teacher forcing, mientras al muestrear los errores se propagan. |
| [1:12:19](https://www.youtube.com/watch?v=Vs85VCzug0I&t=4339s) | **Modelos autorregresivos en la práctica y Flamingo** | Se repasan familias como GPT, OPT y Megatron, y Flamingo combina un LM preentrenado con un extractor de visión para hacer few-shot multimodal. |
| [1:14:55](https://www.youtube.com/watch?v=Vs85VCzug0I&t=4495s) | **Cierre: MAE como caso especial y trade-offs** | Se resume que el autorregresivo es un masked autoencoder con un mask particular, y que los contrastive dan mejores representaciones congeladas mientras los masked sirven mejor si se va a fine-tunear. |

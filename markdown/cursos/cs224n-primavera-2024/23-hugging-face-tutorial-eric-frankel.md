# Hugging Face Tutorial, Eric Frankel

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 23 de 23 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=b80by3Xk_A8)

## Resumen

Tutorial práctico sobre la librería Hugging Face Transformers para usar modelos NLP preentrenados basados en transformers. Cubre tokenizers, carga de modelos con AutoModel, inspección de atención y hidden states, y fine-tuning sobre IMDb con PyTorch puro y con la clase Trainer.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** Hugging Face Hub, Tokenizer y AutoTokenizer, input IDs y attention mask, Padding y truncation, AutoModel y cabezas por tarea, Logits y argmax, Attention weights y hidden states, Fine-tuning con IMDb, Dataset.map y DataLoader, TrainingArguments y Trainer, Early stopping, Checkpoints

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=b80by3Xk_A8&t=4s) | **Introducción al tutorial de Hugging Face** | Se presenta el objetivo del tutorial: usar modelos transformer preentrenados con la librería Hugging Face y dónde consultar la documentación. |
| [01:06](https://www.youtube.com/watch?v=b80by3Xk_A8&t=66s) | **Instalación de Transformers y datasets en Colab** | Se instalan los paquetes transformers y datasets en Colab y se explica para qué sirve cada uno. |
| [02:09](https://www.youtube.com/watch?v=b80by3Xk_A8&t=129s) | **Buscar modelos en el Hugging Face Hub** | Se muestra cómo elegir un modelo preentrenado (BERT, GPT-2, T5) según la tarea, por ejemplo sentiment analysis o zero-shot classification. |
| [03:12](https://www.youtube.com/watch?v=b80by3Xk_A8&t=192s) | **Flujo básico: tokenizer y modelo** | Se describe el pipeline de uso: un tokenizer convierte texto en IDs y el modelo produce una predicción a partir de esos IDs. |
| [05:50](https://www.youtube.com/watch?v=b80by3Xk_A8&t=350s) | **Tokenizers: IDs, attention mask y padding** | Se explica cómo el tokenizer mapea texto a IDs, la diferencia entre versión Python y fast, y el uso de padding, truncation y batch decode. |
| [14:19](https://www.youtube.com/watch?v=b80by3Xk_A8&t=859s) | **AutoModel, cabezas y tipos de arquitectura** | Se comparan arquitecturas encoder (BERT), decoder (GPT-2) y encoder-decoder (BART, T5), y cómo AutoModel carga la clase adecuada según la tarea. |
| [18:36](https://www.youtube.com/watch?v=b80by3Xk_A8&t=1116s) | **Forward pass, logits y cálculo de loss** | Se pasan los inputs por un modelo de clasificación, se interpretan los logits y se obtiene la predicción con argmax y el loss integrado. |
| [24:33](https://www.youtube.com/watch?v=b80by3Xk_A8&t=1473s) | **Inspeccionar atención y hidden states** | Se activan output_attentions y output_hidden_states, se explica el modo eval y se visualiza la atención por capa y por cabeza. |
| [31:24](https://www.youtube.com/watch?v=b80by3Xk_A8&t=1884s) | **Preparar el dataset IMDb para fine-tuning** | Se carga un subconjunto de IMDb, se tokeniza con map en batches, se renombran columnas, se fija formato Torch y se arman DataLoaders. |
| [39:34](https://www.youtube.com/watch?v=b80by3Xk_A8&t=2374s) | **Training loop en PyTorch puro** | Se arma el ciclo de entrenamiento clásico con optimizer, scheduler con weight decay, backpropagation y modo train. |
| [41:09](https://www.youtube.com/watch?v=b80by3Xk_A8&t=2469s) | **Entrenamiento con la clase Trainer** | Se usa TrainingArguments y Trainer para condensar el loop, con métricas personalizadas, callbacks y early stopping. |
| [45:47](https://www.youtube.com/watch?v=b80by3Xk_A8&t=2747s) | **Evaluación, checkpoints y apéndices** | Se ejecutan trainer.train y trainer.predict, se guardan y cargan checkpoints, y se mencionan apéndices sobre generación, datasets custom y pipelines. |
